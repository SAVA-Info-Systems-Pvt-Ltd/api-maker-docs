/**
 * « Paste a table » of the pages docs/v4/docs/databases/ : the columns of a CREATE TABLE, each with its type on another database and what
 * happened to its values when they were moved there. It reads the data files of the docs (docs/data/database_*.json, build/datasets.py),
 * so the tool, the tables of the pages and the files say the same. Everything stays in the browser.
 *
 * A page shows it with :  --8<-- "docs/v4/common/type-converter/<from>-<to>.html"
 * That file loads this script. After a change : npm run tsc-type-converter
 *
 * amConvertTable() has no page in it, so a test can run what it writes on a real database.
 */
interface IAmMove { from_database: string; from_type: string; to_database: string; to_type: string; result: string; what_changes: string; note: string; }
interface IAmKnownType { database: string; type: string; also_called: string; }
interface IAmColumn { name: string; type: string; becomes: string; known: boolean; notes: string[]; measured: string; }
interface IAmTable { columns: IAmColumn[]; sql: string; left: string[]; }

const amLeast = 4;                                                      // letters of a text before something is looked for
// The words which at least one of the five databases refuses as the name of a column (each was tried) : they get quotes
const AM_WORDS = ('access accessible add all alter analyse analyze and any array as asc asensitive asymmetric audit authorization backup before begin between bigint '
    + 'binary blob both break browse bulk by call cascade case cast change char character check checkpoint close cluster clustered coalesce collate collation '
    + 'column comment commit compress compute concurrently condition connect constraint contains containstable continue convert create cross cube cume_dist '
    + 'current current_catalog current_date current_role current_schema current_time current_timestamp current_user cursor database databases date day_hour '
    + 'day_microsecond day_minute day_second dbcc deallocate dec decimal declare default deferrable delayed delete delete_domain_id dense_rank deny desc '
    + 'describe deterministic distinct distinctrow distributed div do do_domain_ids double drop dual each else elseif empty enclosed end errlvl escape '
    + 'escaped except exclusive exec execute exists exit explain external false fetch file fillfactor first_value float float4 float8 for force foreign '
    + 'freetext freetexttable freeze from full fulltext function generated get goto grant group grouping groups having high_priority holdlock '
    + 'hour_microsecond hour_minute hour_second identified identity identity_insert identitycol if ignore ignore_domain_ids ilike immediate in increment '
    + 'index infile initial initially inner inout insensitive insert int int1 int2 int3 int4 int8 integer intersect interval into io_after_gtids '
    + 'io_before_gtids is isnull iterate join json_table key keys kill lag last_value lateral lead leading leave left level library like limit linear lines '
    + 'load localtime localtimestamp lock long longblob longtext loop low_priority manual master_demote_to_replica master_demote_to_slave '
    + 'master_ssl_verify_server_cert match maxextents maxvalue mediumblob mediumint mediumtext merge middleint minus minute_microsecond minute_second '
    + 'mlslabel mod mode modifies modify national natural no_write_to_binlog noaudit nocheck nocompress nonclustered not notnull nowait nth_value ntile null '
    + 'nullif number numeric of off offline offset offsets on online only open opendatasource openquery openrowset openxml optimize optimizer_costs option '
    + 'optionally or order out outer outfile over overlaps page_checksum parallel parse_vcol_expr partition pctfree percent percent_rank pivot placing plan '
    + 'portion precision primary print prior proc procedure public purge qualify raiserror range rank raw read read_write reads readtext real reconfigure '
    + 'recursive ref_system_id references regexp regexp_like release rename repeat replace replication require resignal resource restore restrict return '
    + 'returning revert revoke right rlike rollback row row_number rowcount rowguidcol rowid rownum rows rule save schema schemas second_microsecond select '
    + 'semantickeyphrasetable sensitive separator session session_user set share show shutdown signal similar size smallint some spatial specific sql '
    + 'sql_after_gtids sql_before_gtids sql_big_result sql_calc_found_rows sql_small_result sqlexception sqlstate sqlwarning ssl start starting statistics '
    + 'stats_auto_recalc stats_persistent stats_sample_pages stored straight_join successful symmetric synonym sysdate system system_user table tablesample '
    + 'terminated textsize then tinyblob tinyint tinytext to top trailing tran transaction trigger true truncate tsequal uid undo union unique unlock unpivot '
    + 'unsigned update updatetext usage use user using utc_date utc_time utc_timestamp validate values varbinary varchar varchar2 varcharacter variadic '
    + 'varying vector verbose view virtual waitfor when whenever where while window with write writetext xor year_month zerofill').split(' ');

/** The parts of a text between its commas, those in brackets and quotes left alone. */
function amParts(text: string): string[] {
    const parts: string[] = [];
    let part = '', depth = 0, quote = '';
    for (let i = 0; i < text.length; i++) {
        const c = text[i];
        if (quote) { if (c === quote) quote = ''; } else if (c === "'" || c === '"' || c === '`') quote = c; else if (c === '(') depth++; else if (c === ')') depth--;
        if (c === ',' && !depth && !quote) { parts.push(part.trim()); part = ''; } else part += c;
    }
    return parts.concat(part.trim()).filter(p => p);
}

/** What stands between the brackets of CREATE TABLE …, or the whole text when it is a list of columns. */
function amBody(sql: string): { table: string; body: string } {
    const text = sql.replace(/\/\*[\s\S]*?\*\//g, ' ').replace(/(^|\s)(--|#)[^\n]*/g, '$1');
    const head = /create\s+(?:\w+\s+)*?table\s+(?:if\s+not\s+exists\s+)?([^\s(]+(?:\s*\.\s*[^\s(]+)?)\s*\(/i.exec(text);
    if (!head) return { table: '', body: text };
    let depth = 1, i = head.index + head[0].length;
    const start = i;
    for (; i < text.length && depth; i++) depth += text[i] === '(' ? 1 : text[i] === ')' ? -1 : 0;
    return { table: amBare(head[1].split('.').pop() || ''), body: text.slice(start, depth ? i : i - 1) };
}

const amBare = (name: string) => name.trim().replace(/^[`"\[]|[`"\]]$/g, '');
const amEscape = (text: string) => text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

/** What a type of the list looks like in a statement : « timestamp(p) with time zone » with or without its brackets. */
function amPattern(name: string): RegExp {
    // The brackets stand before the last word in  smallint(5) unsigned , and behind each part of an interval of Oracle
    const found = /^([^(\[]+)(\((?:max|[^)]*)\))?(\[\])?(.*)$/.exec(name.replace(/^(\w+) UNSIGNED$/, '$1() UNSIGNED')) as RegExpExecArray;
    const words = (text: string) => text.trim().split(/\s+/).map(amEscape).join(/^INTERVAL /.test(name) ? '(?:\\s*\\(\\d+\\))?\\s+' : '\\s+');
    const args = found[2] === '(max)' ? '\\s*\\(\\s*max\\s*\\)' : '(?:\\s*\\((?!\\s*max)([^()]*)\\))?';
    return new RegExp('^' + words(found[1]) + args + (found[3] ? '\\s*\\[\\s*\\]' : '(?!\\s*\\[)') + (found[4].trim() ? '\\s*' + words(found[4]) : '') + '(?![\\w])', 'i');
}

interface IAmFoundType { type: string; args: string; text: string; }

function amFindType(rest: string, known: IAmKnownType[]): IAmFoundType | null {
    let best: IAmFoundType | null = null, score = 0;
    for (const one of known) {
        for (const name of [one.type].concat(one.also_called ? one.also_called.split(', ') : [])) {
            const hit = amPattern(name).exec(rest);
            if (!hit) continue;
            const args = (hit[1] || '').trim();
            // The longest wins ; NUMBER(10,2) is NUMBER(p,s), and NUMBER alone is NUMBER
            const now = hit[0].trim().length * 4 + (/\(/.test(one.type) === !!args ? 2 : 0) + (name === one.type ? 1 : 0);
            if (now > score) { score = now; best = { type: one.type, args, text: hit[0].trim() }; }
        }
    }
    return best;
}

/** varchar(n), numeric(p,s) with the numbers of the column. */
function amFill(template: string, args: string): string {
    const numbers = args.split(',').map(a => a.trim().replace(/\s+(char|byte)$/i, ''));
    if (!args) return template.replace(/\((?:n|p|p,s|n CHAR|38,s)\)/, '');
    return template.replace('(p,s)', numbers.length > 1 ? `(${numbers[0]},${numbers[1]})` : `(${numbers[0]})`).replace('(38,s)', `(38,${numbers[1] || 10})`).replace('(p)', `(${numbers[0]})`)
        .replace(/\(n( CHAR|, FLOAT32)?\)/, (all, tail) => `(${numbers[0]}${tail || ''})`);
}

/** A length or a precision the new database does not have. */
function amFit(type: string, to: string, notes: string[]): string {
    const size = Number((/\((\d+)/.exec(type) || ['', '0'])[1]), base = type.replace(/\(.*$/, '').toLowerCase();
    const longer = (limit: number, becomes: string) => { if (size > limit) { notes.push(`Longer than ${limit.toLocaleString('en-US')}.`); return becomes; } return type; };
    if (to === 'SQL Server') {
        if (base === 'nvarchar' || base === 'nchar') return longer(4000, 'nvarchar(max)');
        if (base === 'varbinary' || base === 'binary') return longer(8000, 'varbinary(max)');
    }
    if (to === 'Oracle') {
        if (base === 'varchar2') return longer(4000, 'CLOB');
        if (base === 'char') return longer(2000, `VARCHAR2(${size} CHAR)`);
        if (base === 'raw') return longer(2000, 'BLOB');
    }
    if (to === 'MySQL' || to === 'MariaDB') {
        if (base === 'char' || base === 'binary') return longer(255, type.replace(/^(\w+)/, 'VAR$1'));
        if (base === 'varchar') return longer(16383, 'LONGTEXT');
        if (base === 'varbinary') return longer(65535, 'LONGBLOB');
    }
    if (base === 'decimal' || base === 'number' || base === 'numeric') {
        const most = to === 'SQL Server' || to === 'Oracle' ? 38 : to === 'MySQL' || to === 'MariaDB' ? 65 : 1000;
        if (size > most) { notes.push(`${to} holds ${most} digits.`); return type.replace(/\(\d+/, `(${most}`); }
    }
    return type;
}

const AM_COUNTER: { [db: string]: string } = {
    'MySQL': 'AUTO_INCREMENT', 'MariaDB': 'AUTO_INCREMENT', 'PostgreSQL': 'GENERATED BY DEFAULT AS IDENTITY', 'SQL Server': 'IDENTITY(1,1)', 'Oracle': 'GENERATED BY DEFAULT AS IDENTITY',
};
const AM_QUOTES: { [db: string]: string } = { 'MySQL': '``', 'MariaDB': '``', 'PostgreSQL': '""', 'SQL Server': '[]', 'Oracle': '""', 'MongoDB': '""' };

function amConvertTable(sql: string, from: string, to: string, types: IAmKnownType[], moves: IAmMove[]): IAmTable {
    const { table, body } = amBody(sql);
    const known = types.filter(t => t.database === from), of = moves.filter(m => m.from_database === from && m.to_database === to);
    const columns: IAmColumn[] = [], left: string[] = [], lines: string[] = [];
    const written = (name: string) => (/^[A-Za-z][A-Za-z0-9_]*$/.test(name) && AM_WORDS.indexOf(name.toLowerCase()) < 0 ? name : AM_QUOTES[to][0] + name + AM_QUOTES[to][1]);
    let key = '';
    for (const part of amParts(body)) {
        const line = part.replace(/\s+/g, ' ');
        const primary = /^(?:constraint \S+ )?primary key(?: (?:non)?clustered)?\s*\(([^)]*)\)/i.exec(line);
        if (primary) { key = primary[1].split(',').map(n => amBare(n.trim().replace(/ (asc|desc)$/i, ''))).join(','); continue; }
        if (/^(constraint|unique|key|index|foreign key|check|fulltext|spatial|exclude|period for|like|primary key)\b/i.test(line)) { left.push(line); continue; }
        const cut = /^(`[^`]+`|"[^"]+"|\[[^\]]+\]|[^\s(]+)\s+(.+)$/.exec(line);
        if (!cut) { if (line) left.push(line); continue; }
        const name = amBare(cut[1]), rest = cut[2].replace(/^(?:\[\w+\]\.)?\[(\w+)\]/, '$1');
        let found = amFindType(rest, known);
        if (found && /^(MySQL|MariaDB)$/.test(from) && found.type === 'TINYINT' && found.args === '1') found = { ...found, type: 'BOOLEAN', args: '' };
        const move = found && of.filter(m => m.from_type === (found as IAmFoundType).type)[0];
        if (!found || !move) {
            columns.push({ name, type: rest.split(' ')[0], becomes: '', known: false, notes: [`No type of ${from} by this name : a type of your own, or of an extension.`], measured: '' });
            lines.push(`    -- ${written(name)} : ${rest}`);
            continue;
        }
        const notes: string[] = [], isList = /^(ENUM|enum type)/.test(found.type) && !!found.args;
        // A list of values becomes a text with a CHECK : no type has to be made first
        const longest = Math.max(1, ...amParts(found.args).map(v => v.replace(/^'|'$/g, '').length));
        let becomes = isList && !/^(MySQL|MariaDB)$/.test(to) ? (to === 'PostgreSQL' ? 'text' : to === 'Oracle' ? `VARCHAR2(${longest} CHAR)` : to === 'SQL Server' ? `nvarchar(${longest})` : move.to_type)
            : /^(ENUM|SET)/.test(move.to_type) && found.args ? move.to_type.replace(/\(.*\)/, `(${found.args})`) : amFill(move.to_type, /^SET/.test(found.type) ? String(amParts(found.args).reduce((sum, v) => sum + v.length - 1, 0)) : /^ENUM/.test(found.type) ? '' : found.args);
        if (from === 'Oracle' && found.type === 'NUMBER(p,s)' && /^\d+$|,\s*0$/.test(found.args)) {
            const digits = parseInt(found.args, 10), whole = to === 'MongoDB' ? ['int', 'int', 'long'] : to === 'PostgreSQL' ? ['smallint', 'integer', 'bigint'] : to === 'SQL Server' ? ['smallint', 'int', 'bigint'] : ['SMALLINT', 'INT', 'BIGINT'];
            if (digits <= 18) { becomes = whole[digits <= 4 ? 0 : digits <= 9 ? 1 : 2]; notes.push(`A whole number of up to ${digits} digits.`); }
        }
        if (move.to_type === 'nvarchar(n)' && !found.args && !isList) becomes = 'nvarchar(max)';
        if (/^VARCHAR2\(n/.test(move.to_type) && !found.args && !isList) becomes = 'CLOB';
        if (/^VARCHAR\(n/.test(move.to_type) && !found.args && !isList) becomes = 'LONGTEXT';
        if (!isList) becomes = amFit(becomes, to, notes);
        const counts = /\bauto_increment\b|\bidentity\b/i.test(rest) || /serial$/.test(found.type);
        becomes = becomes.replace(/ (AUTO_INCREMENT|IDENTITY|GENERATED BY DEFAULT AS IDENTITY)$/, '').replace(/^(small|big)?serial$/, (all, size) => ({ small: 'smallint', big: 'bigint' } as { [s: string]: string })[size] || 'integer');
        if (counts && /^(numeric|decimal)\(20,0\)$/.test(becomes)) { becomes = 'bigint'; notes.unshift('A counter has to be a whole number : bigint counts up to 9.2 × 10¹⁸.'); }
        if (/\bprimary key\b/i.test(rest)) key = name;
        if (move.note && !(counts && /^bigint ends at half/.test(move.note))) notes.push(move.note.replace(/^Add a CHECK for the list of values\.$/, 'The CHECK holds the list.'));
        const check = isList && !/^(MySQL|MariaDB|MongoDB)$/.test(to) ? ` CHECK (${written(name)} IN (${amParts(found.args).join(', ')}))` : '';
        columns.push({ name, type: found.text, becomes: becomes + (check ? ' + CHECK' : ''), known: true, notes, measured: move.what_changes });
        lines.push(`    ${written(name)} ${becomes}${counts && AM_COUNTER[to] ? ' ' + AM_COUNTER[to] : ''}${/\bnot null\b/i.test(rest) || (key === name && !counts) ? ' NOT NULL' : ''}${check}`);
    }
    if (key && to !== 'MongoDB') lines.push(`    PRIMARY KEY (${key.split(',').map(written).join(', ')})`);
    const ends = lines.map((l, i) => (/^\s*--/.test(l) || !lines.slice(i + 1).some(next => !/^\s*--/.test(next)) ? l : l + ','));
    return { columns, left, sql: to === 'MongoDB' || !columns.length ? '' : `CREATE TABLE ${written(table || 'my_table')} (\n${ends.join('\n')}\n);` };
}

// ── The page ──

const AM_EXAMPLES: { [db: string]: string } = {
    'MySQL': "CREATE TABLE `orders` (\n  `id` bigint unsigned NOT NULL AUTO_INCREMENT,\n  `customer` varchar(120) NOT NULL,\n  `status` enum('new','paid','sent') NOT NULL DEFAULT 'new',\n  `total` decimal(12,2) NOT NULL,\n  `is_gift` tinyint(1) DEFAULT 0,\n  `details` json,\n  `created_at` datetime(6) NOT NULL,\n  PRIMARY KEY (`id`),\n  KEY `by_customer` (`customer`)\n) ENGINE=InnoDB;",
    'PostgreSQL': 'CREATE TABLE orders (\n  id bigint GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,\n  customer varchar(120) NOT NULL,\n  total numeric(12,2) NOT NULL,\n  is_gift boolean DEFAULT false,\n  tags text[],\n  details jsonb,\n  ref uuid NOT NULL,\n  created_at timestamptz NOT NULL DEFAULT now()\n);',
    'SQL Server': 'CREATE TABLE [dbo].[Orders] (\n  [Id] [int] IDENTITY(1,1) NOT NULL,\n  [Customer] [nvarchar](120) NOT NULL,\n  [Total] [money] NOT NULL,\n  [IsGift] [bit] NULL,\n  [Notes] [nvarchar](max) NULL,\n  [RowGuid] [uniqueidentifier] NOT NULL,\n  [CreatedAt] [datetime2](7) NOT NULL,\n  CONSTRAINT [PK_Orders] PRIMARY KEY CLUSTERED ([Id] ASC)\n);',
    'Oracle': 'CREATE TABLE orders (\n  id NUMBER(10) GENERATED BY DEFAULT AS IDENTITY,\n  customer VARCHAR2(120 CHAR) NOT NULL,\n  total NUMBER(12,2) NOT NULL,\n  is_gift NUMBER(1),\n  notes CLOB,\n  photo BLOB,\n  created_at DATE NOT NULL,\n  sent_at TIMESTAMP(6) WITH TIME ZONE,\n  PRIMARY KEY (id)\n);',
};
AM_EXAMPLES['MariaDB'] = AM_EXAMPLES['MySQL'];

let amTypeData: Promise<[IAmKnownType[], IAmMove[]]> | null = null;
const amLoadTypes = () => amTypeData = amTypeData || Promise.all(['database_column_types', 'database_type_conversions'].map(name => fetch(`/data/${name}.json`).then(r => r.json()).then(d => d.rows))) as Promise<[IAmKnownType[], IAmMove[]]>;

function amTypeConverter(box: HTMLElement) {
    const field = <T extends HTMLElement>(name: string) => box.querySelector(`[name="${name}"]`) as unknown as T;
    const from = field<HTMLSelectElement>('from'), to = field<HTMLSelectElement>('to'), text = field<HTMLTextAreaElement>('sql');
    const rows = box.querySelector('tbody') as HTMLElement, code = box.querySelector('.am-conn__code code') as HTMLElement, out = box.querySelector('.am-types__out') as HTMLElement;
    const left = box.querySelector('.am-types__left') as HTMLElement, copy = box.querySelector('.am-conn__copy') as HTMLButtonElement;
    let example = '';

    const draw = async () => {
        if (!text.value.trim() || text.value === example) { example = AM_EXAMPLES[from.value]; text.value = example; }
        Array.from(to.options).forEach(o => { o.disabled = o.value === from.value; });
        if (to.value === from.value) to.value = from.value === 'PostgreSQL' ? 'MySQL' : 'PostgreSQL';
        const [types, moves] = await amLoadTypes();
        const table = text.value.trim().length < amLeast ? { columns: [], sql: '', left: [] } : amConvertTable(text.value, from.value, to.value, types, moves);
        rows.innerHTML = '';
        for (const column of table.columns) {
            const row = document.createElement('tr');
            const cell = (words: string, tag = '') => {
                const td = document.createElement('td'), inner = tag ? document.createElement(tag) : td;
                inner.textContent = words;
                if (tag) td.appendChild(inner);
                row.appendChild(td);
                return td;
            };
            cell(column.name);
            cell(column.type, 'code');
            cell(column.becomes || '?', 'code');
            const what = cell(column.notes.join(' '));
            if (column.measured) {
                const seen = document.createElement('strong');
                seen.textContent = (what.textContent ? ' ' : '') + 'Tried : ' + column.measured;
                what.appendChild(seen);
            }
            rows.appendChild(row);
        }
        out.hidden = !table.columns.length;
        code.textContent = table.sql;
        (code.closest('.am-conn__out') as HTMLElement).hidden = !table.sql;
        left.textContent = table.left.length ? `Not in the new statement : ${table.left.length === 1 ? 'one key or constraint' : table.left.length + ' keys and constraints'}, and every DEFAULT. Add them after the rows are in.` : 'Every DEFAULT is left out : add them after the rows are in.';
    };

    [from, to].forEach(el => el.addEventListener('change', draw));
    text.addEventListener('input', draw);
    copy.addEventListener('click', async () => {
        await navigator.clipboard.writeText(code.textContent || '');
        copy.textContent = 'Copied';
        setTimeout(() => copy.textContent = 'Copy', 1500);
    });
    // The data files are fetched when the box comes near, not with the page
    const near = new IntersectionObserver(seen => { if (seen.some(s => s.isIntersecting)) { near.disconnect(); draw(); } }, { rootMargin: '300px' });
    near.observe(box);
}

if (typeof document !== 'undefined') document.querySelectorAll<HTMLElement>('.am-types').forEach(amTypeConverter);
