/**
 * The connection string builder of the pages docs/v4/docs/Database-connection-string/ : host, user, password in, the string
 * of each tool out. Everything stays in the browser : nothing is sent and nothing is kept.
 *
 * A page shows it with :  --8<-- "docs/v4/common/connection-builder/<database>.html"
 * That file loads this script, so no other page has it. After a change : npm run tsc-connection-builder
 *
 * amConnectionForms() has no page in it, so a test can run each form against a real database.
 */
type AmConnDatabase = 'postgres' | 'mysql' | 'mariadb' | 'mongodb' | 'sqlserver' | 'oracle';

interface IAmConnValues {
    host: string;
    port: string;
    user: string;
    password: string;
    database: string;           // of Oracle : the service
    tls: boolean;
    kind?: string;              // of MongoDB : 'one' | 'set' | 'srv'
    set?: string;               // of MongoDB : the name of the replica set
    windows?: boolean;          // of SQL Server : sign in with the account of Windows
    trust?: boolean;            // of SQL Server : TrustServerCertificate
}

interface IAmConnForm {
    id: string;
    label: string;
    code: string;
    note?: string;
}

// What a URL may hold as it is : letters, digits and - . _ ~
const amUrl = (text: string) => encodeURIComponent(text).replace(/[!'()*]/g, c => '%' + c.charCodeAt(0).toString(16).toUpperCase());
// A word of a shell, whatever is in it
const amShell = (text: string) => /^[\w.,:\/=@%+-]+$/.test(text) ? text : `'${text.replace(/'/g, `'\\''`)}'`;
// A text of JavaScript, Python, PHP
const amText = (text: string) => `'${text.replace(/\\/g, '\\\\').replace(/'/g, "\\'")}'`;
// A value between ; and ; : quoted when it holds one of the characters which end it
const amPair = (text: string) => /[;'"{}=\s]/.test(text) ? (text.indexOf('"') < 0 ? `"${text}"` : `'${text.replace(/'/g, "''")}'`) : text;
const amBraces = (text: string) => `{${text.replace(/}/g, '}}')}`;

function amConnectionForms(db: AmConnDatabase, v: IAmConnValues): IAmConnForm[] {
    const user = amUrl(v.user), pass = amUrl(v.password);
    const at = v.port ? `${v.host}:${v.port}` : v.host;
    const path = v.database ? '/' + amUrl(v.database) : '';
    const encoded = pass !== v.password ? 'The password is percent-encoded.' : undefined;

    if (db === 'postgres') {
        const query = v.tls ? '?sslmode=require' : '';
        const url = `postgresql://${user}:${pass}@${at}${path}${query}`;
        const libpq = (text: string) => /^[^\s'\\]+$/.test(text) ? text : `'${text.replace(/[\\']/g, c => '\\' + c)}'`;
        return [
            { id: 'am', label: 'API Maker', code: `postgresql://${v.user}:${v.password}@${at}${v.database ? '/' + v.database : ''}${query}`, note: 'The password as it is : API Maker encodes it.' },
            { id: 'url', label: 'URL', code: url, note: encoded },
            { id: 'env', label: '.env', code: `DATABASE_URL="${url}"`, note: 'Prisma, Drizzle, Rails and many others read this name.' },
            { id: 'psql', label: 'psql', code: `psql ${amShell(url)}` },
            { id: 'libpq', label: 'key=value', code: `host=${libpq(v.host)} port=${v.port || '5432'} dbname=${libpq(v.database || v.user)} user=${libpq(v.user)} password=${libpq(v.password)}${v.tls ? ' sslmode=require' : ''}`, note: 'The form of libpq : psql, pg_dump and psycopg read it too.' },
            { id: 'jdbc', label: 'JDBC', code: `jdbc:postgresql://${at}/${amUrl(v.database)}?user=${user}&password=${pass}${v.tls ? '&sslmode=require' : ''}` },
            { id: 'net', label: 'Npgsql, .NET', code: `Host=${v.host};Port=${v.port || '5432'};Database=${amPair(v.database)};Username=${amPair(v.user)};Password=${amPair(v.password)}${v.tls ? ';SSL Mode=Require' : ''}` },
            { id: 'node', label: 'Node.js', code: `import pg from 'pg';\n\nconst pool = new pg.Pool({ connectionString: process.env.DATABASE_URL });`, note: 'DATABASE_URL is the line of the tab .env.' },
            { id: 'python', label: 'Python', code: `# psycopg 3\npsycopg.connect(${amText(url)})\n\n# SQLAlchemy\ncreate_engine(${amText(url.replace('postgresql://', 'postgresql+psycopg://'))})` },
            { id: 'php', label: 'PHP', code: `new PDO('pgsql:host=${v.host};port=${v.port || '5432'};dbname=${v.database}${v.tls ? ';sslmode=require' : ''}', ${amText(v.user)}, ${amText(v.password)});` },
        ];
    }

    if (db === 'mysql' || db === 'mariadb') {
        const url = `${db}://${user}:${pass}@${at}${path}`;
        const forNode = url.replace('mariadb://', 'mysql://');
        const client = db === 'mysql' ? 'mysql' : 'mariadb';
        return [
            { id: 'am', label: 'API Maker', code: `${db}://${v.user}:${v.password}@${at}${v.database ? '/' + v.database : ''}`, note: 'The password as it is : API Maker encodes it.' },
            { id: 'url', label: 'URL', code: url, note: encoded },
            { id: 'env', label: '.env', code: `DATABASE_URL="${forNode}"`, note: db === 'mariadb' ? 'Prisma and most libraries want mysql://, for MariaDB too.' : undefined },
            { id: 'client', label: client, code: `${client} -h ${amShell(v.host)} -P ${v.port || '3306'} -u ${amShell(v.user)} -p ${amShell(v.database)}`.trim(), note: 'A capital P for the port. -p asks for the password.' },
            // Connector/J of MariaDB does not decode its URL, the one of MySQL does (both were tried)
            db === 'mariadb' ? { id: 'jdbc', label: 'JDBC', code: `jdbc:mariadb://${at}/${v.database}?user=${v.user}&password=${v.password}`, note: v.password.indexOf('&') < 0 ? 'The password as it is : this driver does not decode it.' : 'A password with an & does not fit into this URL : give it to getConnection() apart.' }
                : { id: 'jdbc', label: 'JDBC', code: `jdbc:mysql://${at}/${amUrl(v.database)}?user=${user}&password=${pass}` },
            { id: 'net', label: '.NET', code: `Server=${v.host};Port=${v.port || '3306'};Database=${amPair(v.database)};User ID=${amPair(v.user)};Password=${amPair(v.password)};` },
            { id: 'node', label: 'Node.js', code: `import mysql from 'mysql2/promise';\n\nconst pool = mysql.createPool(process.env.DATABASE_URL);`, note: 'DATABASE_URL is the line of the tab .env.' },
            { id: 'python', label: 'Python', code: `# SQLAlchemy, with PyMySQL\ncreate_engine(${amText(forNode.replace('mysql://', 'mysql+pymysql://'))})` },
            { id: 'php', label: 'PHP', code: `new PDO('mysql:host=${v.host};port=${v.port || '3306'};dbname=${v.database};charset=utf8mb4', ${amText(v.user)}, ${amText(v.password)});`, note: v.host === 'localhost' ? 'localhost means the local socket to PHP : write 127.0.0.1 for a port.' : undefined },
            { id: 'go', label: 'Go', code: `sql.Open("mysql", ${JSON.stringify(`${v.user}:${v.password}@tcp(${v.host}:${v.port || '3306'})/${v.database}?parseTime=true`)})`, note: 'go-sql-driver reads its own form : the password as it is.' },
        ];
    }

    if (db === 'mongodb') {
        const hosts = v.host.split(',').map(h => h.trim()).filter(Boolean).map(h => /:\d+$/.test(h) || !v.port ? h : `${h}:${v.port}`).join(',');
        const srv = v.kind === 'srv';
        const query = srv ? 'retryWrites=true&w=majority' : ['authSource=admin', ...(v.kind === 'set' ? [`replicaSet=${amUrl(v.set || 'rs0')}`] : []), ...(v.tls ? ['tls=true'] : [])].join('&');
        const head = srv ? 'mongodb+srv://' : 'mongodb://';
        const where = srv ? v.host.split(',')[0].replace(/:\d+$/, '') : hosts;
        const url = `${head}${user}:${pass}@${where}/${srv ? amUrl(v.database) : ''}?${query}`;
        return [
            { id: 'am', label: 'API Maker', code: `${head}${v.user}:${v.password}@${where}/?${query}`, note: 'The password as it is : API Maker encodes it.' },
            { id: 'url', label: 'URI', code: url, note: encoded },
            { id: 'env', label: '.env', code: `MONGODB_URI="${url}"` },
            { id: 'mongosh', label: 'mongosh', code: `mongosh ${amShell(url)}` },
            { id: 'compass', label: 'Compass', code: url, note: 'Paste it into the box of a new connection.' },
            { id: 'node', label: 'Node.js', code: `import { MongoClient } from 'mongodb';\n\nconst client = new MongoClient(process.env.MONGODB_URI);\nconst db = client.db(${amText(v.database || 'shop')});`, note: 'MONGODB_URI is the line of the tab .env.' },
            { id: 'python', label: 'Python', code: `client = MongoClient(${amText(url)})\ndb = client[${amText(v.database || 'shop')}]` },
            { id: 'java', label: 'Spring', code: `spring.data.mongodb.uri=${url}\nspring.data.mongodb.database=${v.database || 'shop'}` },
        ];
    }

    if (db === 'sqlserver') {
        const named = v.host.indexOf('\\') >= 0;                                // host\instance finds its port itself
        const server = named || !v.port ? v.host : `${v.host},${v.port}`;
        const encrypt = v.tls ? 'True' : 'False', trust = v.trust ? 'True' : 'False';
        const start = `Server=${server};${v.database ? `Database=${amPair(v.database)};` : ''}`;
        const tail = `Encrypt=${encrypt};TrustServerCertificate=${trust};`;
        const login = `User Id=${amPair(v.user)};Password=${amPair(v.password)};`;
        const jdbcHost = named ? v.host.replace('\\', '\\\\') : `${v.host}${v.port ? ':' + v.port : ''}`;
        const odbc = `Driver={ODBC Driver 18 for SQL Server};Server=${named ? v.host : 'tcp:' + server};${v.database ? `Database=${v.database};` : ''}${v.windows ? 'Trusted_Connection=yes;' : `Uid=${v.user};Pwd=${amBraces(v.password)};`}Encrypt=${v.tls ? 'yes' : 'no'};TrustServerCertificate=${v.trust ? 'yes' : 'no'};`;
        const forms: IAmConnForm[] = [
            { id: 'net', label: '.NET, ADO.NET', code: start + (v.windows ? 'Integrated Security=True;' : login) + tail },
            { id: 'jdbc', label: 'JDBC', code: `jdbc:sqlserver://${jdbcHost};${v.database ? `databaseName=${v.database};` : ''}${v.windows ? 'integratedSecurity=true;' : `user=${v.user};password=${amBraces(v.password)};`}encrypt=${v.tls};trustServerCertificate=${!!v.trust};` },
            { id: 'odbc', label: 'ODBC, pyodbc', code: odbc },
            { id: 'sqlcmd', label: 'sqlcmd', code: `sqlcmd -S ${amShell(server)}${v.database ? ` -d ${amShell(v.database)}` : ''} ${v.windows ? '-E' : `-U ${amShell(v.user)} -P ${amShell(v.password)}`}${v.trust ? ' -C' : ''}`, note: '-C trusts the certificate of the server.' },
        ];
        if (!v.windows) {
            forms.unshift({ id: 'am', label: 'API Maker', code: start + login + tail });
            forms.push(
                { id: 'node', label: 'Node.js', code: `import sql from 'mssql';\n\nawait sql.connect(${amText(start + login + tail)});` },
                { id: 'php', label: 'PHP', code: `new PDO('sqlsrv:Server=${server};Database=${v.database};Encrypt=${v.tls ? 1 : 0};TrustServerCertificate=${v.trust ? 1 : 0}', ${amText(v.user)}, ${amText(v.password)});` },
                { id: 'prisma', label: 'Prisma', code: `DATABASE_URL="sqlserver://${v.host}${v.port ? ':' + v.port : ''};database=${v.database};user=${v.user};password=${amBraces(v.password)};encrypt=${v.tls};trustServerCertificate=${!!v.trust}"` });
        }
        return forms;
    }

    // Oracle : the user and the password stand apart from the address
    const service = `${v.host}:${v.port || '1521'}/${v.database}`;
    const quoted = `"${v.password}"`;
    return [
        { id: 'am', label: 'API Maker', code: `oracle: ${amText(service)},\noracle_username: ${amText(v.user)},\noracle_password: ${amText(v.password)},`, note: 'Three keys below connectionString of the secret.' },
        { id: 'easy', label: 'Easy Connect', code: service },
        { id: 'sqlplus', label: 'SQL*Plus', code: `sqlplus ${amShell(`${v.user}/${/^[A-Za-z]\w*$/.test(v.password) ? v.password : quoted}@//${service}`)}` },
        { id: 'jdbc', label: 'JDBC', code: `jdbc:oracle:thin:@//${service}`, note: 'The user and the password are given to getConnection().' },
        { id: 'net', label: 'ODP.NET', code: `User Id=${v.user};Password=${amPair(v.password)};Data Source=//${service};` },
        { id: 'python', label: 'Python', code: `oracledb.connect(user=${amText(v.user)}, password=${amText(v.password)}, dsn=${amText(service)})` },
        { id: 'node', label: 'Node.js', code: `import oracledb from 'oracledb';\n\nawait oracledb.getConnection({\n    user: ${amText(v.user)},\n    password: ${amText(v.password)},\n    connectString: ${amText(service)},\n});` },
        { id: 'tns', label: 'tnsnames.ora', code: `SHOP =\n  (DESCRIPTION =\n    (ADDRESS = (PROTOCOL = TCP)(HOST = ${v.host})(PORT = ${v.port || '1521'}))\n    (CONNECT_DATA = (SERVICE_NAME = ${v.database}))\n  )` },
    ];
}

// ── The page ──

function amConnectionBuilder(box: HTMLElement) {
    const db = box.getAttribute('data-db') as AmConnDatabase;
    const form = box.querySelector('form') as HTMLFormElement;
    const tabs = box.querySelector('.am-conn__tabs') as HTMLElement;
    const code = box.querySelector('.am-conn__code code') as HTMLElement;
    const note = box.querySelector('.am-conn__note') as HTMLElement;
    const copy = box.querySelector('.am-conn__copy') as HTMLButtonElement;
    let chosen = '';

    const field = (name: string) => form.elements.namedItem(name) as HTMLInputElement | HTMLSelectElement | null;
    const text = (name: string) => (field(name)?.value ?? '').trim();
    const ticked = (name: string) => !!(field(name) as HTMLInputElement | null)?.checked;

    const draw = () => {
        const values: IAmConnValues = {
            host: text('host') || '127.0.0.1', port: text('port'), user: text('user'), password: field('password')?.value ?? '', database: text('database'),
            tls: ticked('tls'), kind: text('kind'), set: text('set'), windows: ticked('windows'), trust: ticked('trust'),
        };
        // Fields which say nothing for this choice are away
        form.querySelectorAll<HTMLElement>('[data-when]').forEach(el => {
            const [name, wanted] = (el.getAttribute('data-when') || '').split('=');
            const value = name === 'windows' ? String(!!values.windows) : text(name);
            el.hidden = wanted.split('|').indexOf(value) < 0;
        });
        const forms = amConnectionForms(db, values);
        if (!forms.some(f => f.id === chosen)) chosen = forms[0].id;
        tabs.innerHTML = '';
        for (const f of forms) {
            const tab = document.createElement('button');
            tab.type = 'button';
            tab.className = 'am-conn__tab';
            tab.textContent = f.label;
            tab.setAttribute('aria-pressed', String(f.id === chosen));
            tab.addEventListener('click', () => { chosen = f.id; draw(); (tabs.querySelector('[aria-pressed="true"]') as HTMLElement).focus(); });
            tabs.appendChild(tab);
        }
        const now = forms.filter(f => f.id === chosen)[0];
        code.textContent = now.code;
        note.textContent = now.note ?? '';
    };

    form.addEventListener('input', draw);
    form.addEventListener('submit', e => e.preventDefault());
    copy.addEventListener('click', async () => {
        await navigator.clipboard.writeText(code.textContent ?? '');
        copy.textContent = 'Copied';
        setTimeout(() => copy.textContent = 'Copy', 1500);
    });
    draw();
}

if (typeof document !== 'undefined') document.querySelectorAll<HTMLElement>('.am-conn').forEach(amConnectionBuilder);
