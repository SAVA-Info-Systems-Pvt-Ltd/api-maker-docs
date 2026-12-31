// The words of an error, however it was copied : small letters, no quotes, no line breaks
const amPlainError = (text) => text.toLowerCase().replace(/[“”„‘’`'"\\]/g, '').replace(/\s+/g, ' ').trim();
// 'relation "…" does not exist' : what stands for « … » differs each time
function amMessageOf(text) {
    const parts = amPlainError(text).replace(/[.:]+$/, '').split('…').map(part => part.trim()).filter(part => part);
    const size = parts.join('').length;
    return size < 9 || parts.join(' ').indexOf(' ') < 0 ? null : { size, pattern: new RegExp(parts.map(part => part.replace(/[.*+?^${}()|[\]]/g, '\\$&')).join('.*?')) };
}
const amMessagesOf = (texts) => texts.map(amMessageOf).filter(message => message);
const amCodeTexts = (el) => Array.from(el.querySelectorAll('code')).map(code => code.textContent || '');
const amCodesOf = (texts) => texts.map(amPlainError).filter(text => /^[a-z0-9_]{5,}$/.test(text));
const amLine = (text) => (text || '').replace(/\s+/g, ' ').trim();
// The rows of <div class="am-codes"> : the code stands in one of the first two cells, a message in the last one when it is in `code`
function amReadCodes(page) {
    const found = [];
    page.querySelectorAll('.am-codes h3[id]').forEach(h => {
        const title = amLine((h.textContent || '').replace('¶', '')).replace(/ : [^:]*$/, '');
        let table = h, text = '';
        while ((table = table.nextElementSibling) && !/^H[23]$/.test(table.tagName)) {
            if (table.tagName === 'P' && !text)
                text = amLine(table.textContent);
            table.querySelectorAll('tbody tr').forEach(row => {
                const cells = Array.from(row.cells), last = cells[cells.length - 1], coded = cells[0].querySelector('code') ? cells[0] : cells[1];
                const codes = amCodeTexts(coded), says = cells[0] === coded ? [] : amCodeTexts(last);
                found.push({
                    title: says.length ? `${title}, ${amLine(cells[0].textContent)} : ${codes[0]}` : codes.join(' : '), text: says.length ? text : amLine(last.textContent), target: row,
                    codes: codes.map(amPlainError).filter(code => /^[a-z0-9_-]+$/.test(code)), messages: amMessagesOf(says.concat(says.map(message => message.split('. ')[0]))), // SQL Server says three sentences : the first is enough
                });
            });
        }
    });
    return found;
}
// A number of three digits is a code only behind a word which says so : « Msg 547 », « error 2 », « code: 48 »
const amHasCode = (words, text, code) => (code.length > 3 || !/^\d+$/.test(code) ? words.indexOf(` ${code.replace(/-/g, ' ')} `) >= 0 : new RegExp(`(?:error|errno|msg|code|number)\\W{0,4}${code}\\b`).test(text));
function amReadErrors(page) {
    const found = amReadCodes(page);
    if (found.length)
        return found;
    page.querySelectorAll('h3[id]').forEach(h => {
        const title = amLine((h.textContent || '').replace('¶', ''));
        const code = /^(PGRST\d+|\d\w{4})\b/.exec(title), name = /\((\w+)\)$/.exec(title);
        const words = title.replace(/^\S+ : /, '').replace(/ \(\w+\)$/, '').split(', ');
        let text = '';
        for (let el = h.nextElementSibling; el && !/^H[23]$/.test(el.tagName); el = el.nextElementSibling) {
            if (!/^(P|UL|OL)$/.test(el.tagName))
                continue;
            text += ' ' + amLine(el.textContent);
            el.querySelectorAll('strong code').forEach(said => words.push(said.textContent || '')); // the other messages of the same error
        }
        found.push({ title, text: text.trim(), target: h, codes: [code, name].map(part => (part ? part[1].toLowerCase() : '')).filter(part => part), messages: amMessagesOf(words) });
    });
    page.querySelectorAll('table tbody tr').forEach(row => {
        const cells = Array.from(row.cells), last = cells[cells.length - 1], what = amLine(last.textContent);
        if (cells.length < 4 || !cells[0].querySelector('code') || /^above/i.test(what))
            return; // « Above » : its heading says it
        const said = cells[cells.length - 2];
        const messages = said.querySelector('code') ? amCodeTexts(said) : [said.textContent || ''];
        found.push({
            title: `${amLine(cells[0].textContent)} : ${amLine(said.textContent)}`, text: what, target: row,
            codes: amCodesOf(amCodeTexts(cells[0])).filter(code => !/^(unexpected_failure|validation_failed)$/.test(code)),
            messages: amMessagesOf(messages.concat(amCodeTexts(cells[0]))),
        });
    });
    return found;
}
// The code counts most, then the longest message
function amFindError(errors, pasted) {
    const text = amPlainError(pasted);
    if (text.length < 4)
        return [];
    const words = ` ${text.replace(/[^a-z0-9_]+/g, ' ')} `;
    return errors
        .map(error => ({
        error,
        score: (error.codes.some(code => amHasCode(words, text, code)) ? 100 : 0)
            + Math.max(0, ...error.messages.map(message => (message.pattern.test(text) ? message.size : 0))),
    }))
        .filter(hit => hit.score > 0)
        .sort((a, b) => b.score - a.score)
        .slice(0, 3)
        .map(hit => hit.error);
}
function amErrorFinder(box) {
    const page = box.closest('article');
    const input = box.querySelector('textarea');
    const list = box.querySelector('.am-find__hits');
    let errors = null;
    input.addEventListener('input', () => {
        errors = errors || amReadErrors(page);
        const hits = amFindError(errors, input.value);
        list.innerHTML = '';
        for (const hit of hits) {
            const item = document.createElement('li'), link = document.createElement('a'), text = document.createElement('span');
            link.textContent = hit.title;
            link.href = hit.target.id ? '#' + hit.target.id : '#';
            link.addEventListener('click', e => {
                e.preventDefault();
                hit.target.scrollIntoView({ block: 'center' });
                hit.target.classList.add('am-found');
                setTimeout(() => hit.target.classList.remove('am-found'), 2600);
            });
            text.textContent = hit.text.length > 260 ? hit.text.slice(0, 257) + '…' : hit.text;
            item.append(link, text);
            list.appendChild(item);
        }
        if (!hits.length && input.value.trim().length > 8) {
            const item = document.createElement('li');
            item.textContent = 'Not on this page. Try the code alone, or a few words of the message.';
            list.appendChild(item);
        }
    });
}
if (typeof document !== 'undefined')
    document.querySelectorAll('.am-find').forEach(amErrorFinder);
