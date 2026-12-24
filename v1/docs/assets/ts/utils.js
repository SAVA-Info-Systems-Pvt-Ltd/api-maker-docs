var EDocsEventType;
(function (EDocsEventType) {
    EDocsEventType["TEXT_SELECTED"] = "TEXT_SELECTED";
    EDocsEventType["TEXT_COPIED"] = "TEXT_COPIED";
    EDocsEventType["INSERT_CODE"] = "INSERT_CODE";
})(EDocsEventType || (EDocsEventType = {}));
const textMap = {
    'getall': '/examples/getAll/',
    // g.sys.system
    'system': '/examples/sys/system/system.html',
    'sys.system': '/examples/sys/system/system.html',
    'g.sys.system': '/examples/sys/system/system.html',
    'encrypt': '/examples/sys/system/encrypt.html',
    'system.encrypt': '/examples/sys/system/encrypt.html',
    'sys.system.encrypt': '/examples/sys/system/encrypt.html',
    'g.sys.system.encrypt': '/examples/sys/system/encrypt.html',
    'decrypt': '/examples/sys/system/decrypt.html',
    'system.decrypt': '/examples/sys/system/decrypt.html',
    'sys.system.decrypt': '/examples/sys/system/decrypt.html',
    'g.sys.system.decrypt': '/examples/sys/system/decrypt.html',
    'hash': '/examples/sys/system/hash.html',
    'system.hash': '/examples/sys/system/hash.html',
    'sys.system.hash': '/examples/sys/system/hash.html',
    'g.sys.system.hash': '/examples/sys/system/hash.html',
    'getToken': '/examples/sys/system/getToken.html',
    'system.getToken': '/examples/sys/system/getToken.html',
    'sys.system.getToken': '/examples/sys/system/getToken.html',
    'g.sys.system.getToken': '/examples/sys/system/getToken.html',
    'callExternalApi': '/examples/sys/system/callExternalApi.html',
    'system.callExternalApi': '/examples/sys/system/callExternalApi.html',
    'sys.system.callExternalApi': '/examples/sys/system/callExternalApi.html',
    'g.sys.system.callExternalApi': '/examples/sys/system/callExternalApi.html',
    'getSecret': '/examples/sys/system/getSecret.html',
    'system.getSecret': '/examples/sys/system/getSecret.html',
    'sys.system.getSecret': '/examples/sys/system/getSecret.html',
    'g.sys.system.getSecret': '/examples/sys/system/getSecret.html',
    'getKey': '/examples/sys/cache/getKey.html',
    'cache.getKey': '/examples/sys/cache/getKey.html',
    'sys.cache.getKey': '/examples/sys/cache/getKey.html',
    'g.sys.cache.getKey': '/examples/sys/cache/getKey.html',
    'setKey': '/examples/sys/cache/setKey.html',
    'cache.setKey': '/examples/sys/cache/setKey.html',
    'sys.cache.setKey': '/examples/sys/cache/setKey.html',
    'g.sys.cache.setKey': '/examples/sys/cache/setKey.html',
    'removeKey': '/examples/sys/cache/removeKey.html',
    'cache.removeKey': '/examples/sys/cache/removeKey.html',
    'sys.cache.removeKey': '/examples/sys/cache/removeKey.html',
    'g.sys.cache.removeKey': '/examples/sys/cache/removeKey.html',
    'resetCacheDB': '/examples/sys/cache/resetCacheDB.html',
    'cache.resetCacheDB': '/examples/sys/cache/resetCacheDB.html',
    'sys.cache.resetCacheDB': '/examples/sys/cache/resetCacheDB.html',
    'g.sys.cache.resetCacheDB': '/examples/sys/cache/resetCacheDB.html',
    'resetCacheThirdPartyApis': '/examples/sys/cache/resetCacheThirdPartyApis.html',
    'cache.resetCacheThirdPartyApis': '/examples/sys/cache/resetCacheThirdPartyApis.html',
    'sys.cache.resetCacheThirdPartyApis': '/examples/sys/cache/resetCacheThirdPartyApis.html',
    'g.sys.cache.resetCacheThirdPartyApis': '/examples/sys/cache/resetCacheThirdPartyApis.html',
    'resetCacheCustomApis': '/examples/sys/cache/resetCacheCustomApis.html',
    'cache.resetCacheCustomApis': '/examples/sys/cache/resetCacheCustomApis.html',
    'sys.cache.resetCacheCustomApis': '/examples/sys/cache/resetCacheCustomApis.html',
    'g.sys.cache.resetCacheCustomApis': '/examples/sys/cache/resetCacheCustomApis.html',
    'resetCacheSystemApis': '/examples/sys/cache/resetCacheSystemApis.html',
    'cache.resetCacheSystemApis': '/examples/sys/cache/resetCacheSystemApis.html',
    'sys.cache.resetCacheSystemApis': '/examples/sys/cache/resetCacheSystemApis.html',
    'g.sys.cache.resetCacheSystemApis': '/examples/sys/cache/resetCacheSystemApis.html',
    'getTableMeta': '/examples/sys/system/getTableMeta.html',
    'system.getTableMeta': '/examples/sys/system/getTableMeta.html',
    'sys.system.getTableMeta': '/examples/sys/system/getTableMeta.html',
    'g.sys.system.getTableMeta': '/examples/sys/system/getTableMeta.html',
    'emitEvent': '/examples/sys/system/emitEvent.html',
    'system.emitEvent': '/examples/sys/system/emitEvent.html',
    'sys.system.emitEvent': '/examples/sys/system/emitEvent.html',
    'g.sys.system.emitEvent': '/examples/sys/system/emitEvent.html',
    'emitEventWS': '/examples/sys/system/emitEventWS.html',
    'system.emitEventWS': '/examples/sys/system/emitEventWS.html',
    'sys.system.emitEventWS': '/examples/sys/system/emitEventWS.html',
    'g.sys.system.emitEventWS': '/examples/sys/system/emitEventWS.html',
    'isValidDataForTable': '/examples/sys/system/isValidDataForTable.html',
    'system.isValidDataForTable': '/examples/sys/system/isValidDataForTable.html',
    'sys.system.isValidDataForTable': '/examples/sys/system/isValidDataForTable.html',
    'g.sys.system.isValidDataForTable': '/examples/sys/system/isValidDataForTable.html',
    'isValidDataForCustomAPI': '/examples/sys/system/isValidDataForCustomAPI.html',
    'system.isValidDataForCustomAPI': '/examples/sys/system/isValidDataForCustomAPI.html',
    'sys.system.isValidDataForCustomAPI': '/examples/sys/system/isValidDataForCustomAPI.html',
    'g.sys.system.isValidDataForCustomAPI': '/examples/sys/system/isValidDataForCustomAPI.html',
    'isValidDataForThirdPartyAPI': '/examples/sys/system/isValidDataForThirdPartyAPI.html',
    'system.isValidDataForThirdPartyAPI': '/examples/sys/system/isValidDataForThirdPartyAPI.html',
    'sys.system.isValidDataForThirdPartyAPI': '/examples/sys/system/isValidDataForThirdPartyAPI.html',
    'g.sys.system.isValidDataForThirdPartyAPI': '/examples/sys/system/isValidDataForThirdPartyAPI.html',
    'executeQuery': '/examples/sys/system/executeQuery.html',
    'system.executeQuery': '/examples/sys/system/executeQuery.html',
    'sys.system.executeQuery': '/examples/sys/system/executeQuery.html',
    'g.sys.system.executeQuery': '/examples/sys/system/executeQuery.html',
    // g.sys.db.gen
    'aggregateGen': '/examples/sys/db/gen/aggregateGen.html',
    'gen.aggregateGen': '/examples/sys/db/gen/aggregateGen.html',
    'db.gen.aggregateGen': '/examples/sys/db/gen/aggregateGen.html',
    'sys.db.gen.aggregateGen': '/examples/sys/db/gen/aggregateGen.html',
    'g.sys.db.gen.aggregateGen': '/examples/sys/db/gen/aggregateGen.html',
    'arrayOperationsGen': '/examples/sys/db/gen/arrayOperationsGen.html',
    'gen.arrayOperationsGen': '/examples/sys/db/gen/arrayOperationsGen.html',
    'db.gen.arrayOperationsGen': '/examples/sys/db/gen/arrayOperationsGen.html',
    'sys.db.gen.arrayOperationsGen': '/examples/sys/db/gen/arrayOperationsGen.html',
    'g.sys.db.gen.arrayOperationsGen': '/examples/sys/db/gen/arrayOperationsGen.html',
    'countGen': '/examples/sys/db/gen/countGen.html',
    'gen.countGen': '/examples/sys/db/gen/countGen.html',
    'db.gen.countGen': '/examples/sys/db/gen/countGen.html',
    'sys.db.gen.countGen': '/examples/sys/db/gen/countGen.html',
    'g.sys.db.gen.countGen': '/examples/sys/db/gen/countGen.html',
    'distinctGen': '/examples/sys/db/gen/distinctGen.html',
    'gen.distinctGen': '/examples/sys/db/gen/distinctGen.html',
    'db.gen.distinctGen': '/examples/sys/db/gen/distinctGen.html',
    'sys.db.gen.distinctGen': '/examples/sys/db/gen/distinctGen.html',
    'g.sys.db.gen.distinctGen': '/examples/sys/db/gen/distinctGen.html',
    'distinctQueryGen': '/examples/sys/db/gen/distinctQueryGen.html',
    'gen.distinctQueryGen': '/examples/sys/db/gen/distinctQueryGen.html',
    'db.gen.distinctQueryGen': '/examples/sys/db/gen/distinctQueryGen.html',
    'sys.db.gen.distinctQueryGen': '/examples/sys/db/gen/distinctQueryGen.html',
    'g.sys.db.gen.distinctQueryGen': '/examples/sys/db/gen/distinctQueryGen.html',
    'getAllGen': '/examples/sys/db/gen/getAllGen.html',
    'gen.getAllGen': '/examples/sys/db/gen/getAllGen.html',
    'db.gen.getAllGen': '/examples/sys/db/gen/getAllGen.html',
    'sys.db.gen.getAllGen': '/examples/sys/db/gen/getAllGen.html',
    'g.sys.db.gen.getAllGen': '/examples/sys/db/gen/getAllGen.html',
    'getAllByStreamGen': '/examples/sys/db/gen/getAllByStreamGen.html',
    'gen.getAllByStreamGen': '/examples/sys/db/gen/getAllByStreamGen.html',
    'db.gen.getAllByStreamGen': '/examples/sys/db/gen/getAllByStreamGen.html',
    'sys.db.gen.getAllByStreamGen': '/examples/sys/db/gen/getAllByStreamGen.html',
    'g.sys.db.gen.getAllByStreamGen': '/examples/sys/db/gen/getAllByStreamGen.html',
    'getByIdGen': '/examples/sys/db/gen/getByIdGen.html',
    'gen.getByIdGen': '/examples/sys/db/gen/getByIdGen.html',
    'db.gen.getByIdGen': '/examples/sys/db/gen/getByIdGen.html',
    'sys.db.gen.getByIdGen': '/examples/sys/db/gen/getByIdGen.html',
    'g.sys.db.gen.getByIdGen': '/examples/sys/db/gen/getByIdGen.html',
    'masterSaveGen': '/examples/sys/db/gen/masterSaveGen.html',
    'gen.masterSaveGen': '/examples/sys/db/gen/masterSaveGen.html',
    'db.gen.masterSaveGen': '/examples/sys/db/gen/masterSaveGen.html',
    'sys.db.gen.masterSaveGen': '/examples/sys/db/gen/masterSaveGen.html',
    'g.sys.db.gen.masterSaveGen': '/examples/sys/db/gen/masterSaveGen.html',
    'queryGen': '/examples/sys/db/gen/queryGen.html',
    'gen.queryGen': '/examples/sys/db/gen/queryGen.html',
    'db.gen.queryGen': '/examples/sys/db/gen/queryGen.html',
    'sys.db.gen.queryGen': '/examples/sys/db/gen/queryGen.html',
    'g.sys.db.gen.queryGen': '/examples/sys/db/gen/queryGen.html',
    'queryByStreamGen': '/examples/sys/db/gen/queryByStreamGen.html',
    'gen.queryByStreamGen': '/examples/sys/db/gen/queryByStreamGen.html',
    'db.gen.queryByStreamGen': '/examples/sys/db/gen/queryByStreamGen.html',
    'sys.db.gen.queryByStreamGen': '/examples/sys/db/gen/queryByStreamGen.html',
    'g.sys.db.gen.queryByStreamGen': '/examples/sys/db/gen/queryByStreamGen.html',
    'removeByIdGen': '/examples/sys/db/gen/removeByIdGen.html',
    'gen.removeByIdGen': '/examples/sys/db/gen/removeByIdGen.html',
    'db.gen.removeByIdGen': '/examples/sys/db/gen/removeByIdGen.html',
    'sys.db.gen.removeByIdGen': '/examples/sys/db/gen/removeByIdGen.html',
    'g.sys.db.gen.removeByIdGen': '/examples/sys/db/gen/removeByIdGen.html',
    'removeByQueryGen': '/examples/sys/db/gen/removeByQueryGen.html',
    'gen.removeByQueryGen': '/examples/sys/db/gen/removeByQueryGen.html',
    'db.gen.removeByQueryGen': '/examples/sys/db/gen/removeByQueryGen.html',
    'sys.db.gen.removeByQueryGen': '/examples/sys/db/gen/removeByQueryGen.html',
    'g.sys.db.gen.removeByQueryGen': '/examples/sys/db/gen/removeByQueryGen.html',
    'replaceByIdGen': '/examples/sys/db/gen/replaceByIdGen.html',
    'gen.replaceByIdGen': '/examples/sys/db/gen/replaceByIdGen.html',
    'db.gen.replaceByIdGen': '/examples/sys/db/gen/replaceByIdGen.html',
    'sys.db.gen.replaceByIdGen': '/examples/sys/db/gen/replaceByIdGen.html',
    'g.sys.db.gen.replaceByIdGen': '/examples/sys/db/gen/replaceByIdGen.html',
    'saveSingleOrMultipleGen': '/examples/sys/db/gen/saveSingleOrMultipleGen.html',
    'gen.saveSingleOrMultipleGen': '/examples/sys/db/gen/saveSingleOrMultipleGen.html',
    'db.gen.saveSingleOrMultipleGen': '/examples/sys/db/gen/saveSingleOrMultipleGen.html',
    'sys.db.gen.saveSingleOrMultipleGen': '/examples/sys/db/gen/saveSingleOrMultipleGen.html',
    'g.sys.db.gen.saveSingleOrMultipleGen': '/examples/sys/db/gen/saveSingleOrMultipleGen.html',
    'updateByIdGen': '/examples/sys/db/gen/updateByIdGen.html',
    'gen.updateByIdGen': '/examples/sys/db/gen/updateByIdGen.html',
    'db.gen.updateByIdGen': '/examples/sys/db/gen/updateByIdGen.html',
    'sys.db.gen.updateByIdGen': '/examples/sys/db/gen/updateByIdGen.html',
    'g.sys.db.gen.updateByIdGen': '/examples/sys/db/gen/updateByIdGen.html',
    'updateManyGen': '/examples/sys/db/gen/updateManyGen.html',
    'gen.updateManyGen': '/examples/sys/db/gen/updateManyGen.html',
    'db.gen.updateManyGen': '/examples/sys/db/gen/updateManyGen.html',
    'sys.db.gen.updateManyGen': '/examples/sys/db/gen/updateManyGen.html',
    'g.sys.db.gen.updateManyGen': '/examples/sys/db/gen/updateManyGen.html',
    // g.sys.db
    'gen': '/examples/sys/db/gen.html',
    'db.gen': '/examples/sys/db/gen.html',
    'sys.db.gen': '/examples/sys/db/gen.html',
    'g.sys.db.gen': '/examples/sys/db/gen.html',
    'aggregate': '/examples/sys/db/aggregate.html',
    'db.aggregate': '/examples/sys/db/aggregate.html',
    'sys.db.aggregate': '/examples/sys/db/aggregate.html',
    'g.sys.db.aggregate': '/examples/sys/db/aggregate.html',
    'arrayOperations': '/examples/sys/db/arrayOperations.html',
    'db.arrayOperations': '/examples/sys/db/arrayOperations.html',
    'sys.db.arrayOperations': '/examples/sys/db/arrayOperations.html',
    'g.sys.db.arrayOperations': '/examples/sys/db/arrayOperations.html',
    'count': '/examples/sys/db/count.html',
    'db.count': '/examples/sys/db/count.html',
    'sys.db.count': '/examples/sys/db/count.html',
    'g.sys.db.count': '/examples/sys/db/count.html',
    'distinct': '/examples/sys/db/distinct.html',
    'db.distinct': '/examples/sys/db/distinct.html',
    'sys.db.distinct': '/examples/sys/db/distinct.html',
    'g.sys.db.distinct': '/examples/sys/db/distinct.html',
    'distinctQuery': '/examples/sys/db/distinctQuery.html',
    'db.distinctQuery': '/examples/sys/db/distinctQuery.html',
    'sys.db.distinctQuery': '/examples/sys/db/distinctQuery.html',
    'g.sys.db.distinctQuery': '/examples/sys/db/distinctQuery.html',
    'APIs': '/examples/sys/db/apis.html',
    'Instance APIs Schema': '/examples/sys/db/instanceApiSchema.html',
    'Instance APIs Generated': '/examples/sys/db/instanceApiGenerated.html',
    'System APIs': '/examples/sys/db/systemApis.html',
    'getAll': '/examples/sys/db/getAll.html',
    'db.getAll': '/examples/sys/db/getAll.html',
    'sys.db.getAll': '/examples/sys/db/getAll.html',
    'g.sys.db.getAll': '/examples/sys/db/getAll.html',
    'getAllByStream': '/examples/sys/db/getAllByStream.html',
    'db.getAllByStream': '/examples/sys/db/getAllByStream.html',
    'sys.db.getAllByStream': '/examples/sys/db/getAllByStream.html',
    'g.sys.db.getAllByStream': '/examples/sys/db/getAllByStream.html',
    'getById': '/examples/sys/db/getById.html',
    'db.getById': '/examples/sys/db/getById.html',
    'sys.db.getById': '/examples/sys/db/getById.html',
    'g.sys.db.getById': '/examples/sys/db/getById.html',
    'masterSave': '/examples/sys/db/masterSave.html',
    'db.masterSave': '/examples/sys/db/masterSave.html',
    'sys.db.masterSave': '/examples/sys/db/masterSave.html',
    'g.sys.db.masterSave': '/examples/sys/db/masterSave.html',
    'query': '/examples/sys/db/query.html',
    'db.query': '/examples/sys/db/query.html',
    'sys.db.query': '/examples/sys/db/query.html',
    'g.sys.db.query': '/examples/sys/db/query.html',
    'queryByStream': '/examples/sys/db/queryByStream.html',
    'db.gen.queryByStream': '/examples/sys/db/queryByStream.html',
    'sys.db.queryByStream': '/examples/sys/db/queryByStream.html',
    'g.sys.db.queryByStream': '/examples/sys/db/queryByStream.html',
    'removeById': '/examples/sys/db/removeById.html',
    'db.removeById': '/examples/sys/db/removeById.html',
    'sys.db.removeById': '/examples/sys/db/removeById.html',
    'g.sys.db.removeById': '/examples/sys/db/removeById.html',
    'removeByQuery': '/examples/sys/db/removeByQuery.html',
    'db.removeByQuery': '/examples/sys/db/removeByQuery.html',
    'sys.db.removeByQuery': '/examples/sys/db/removeByQuery.html',
    'g.sys.db.removeByQuery': '/examples/sys/db/removeByQuery.html',
    'replaceById': '/examples/sys/db/replaceById.html',
    'db.replaceById': '/examples/sys/db/replaceById.html',
    'sys.db.replaceById': '/examples/sys/db/replaceById.html',
    'g.sys.db.replaceById': '/examples/sys/db/replaceById.html',
    'saveSingleOrMultiple': '/examples/sys/db/saveSingleOrMultiple.html',
    'db.saveSingleOrMultiple': '/examples/sys/db/saveSingleOrMultiple.html',
    'sys.db.saveSingleOrMultiple': '/examples/sys/db/saveSingleOrMultiple.html',
    'g.sys.db.saveSingleOrMultiple': '/examples/sys/db/saveSingleOrMultiple.html',
    'updateById': '/examples/sys/db/updateById.html',
    'db.updateById': '/examples/sys/db/updateById.html',
    'sys.db.updateById': '/examples/sys/db/updateById.html',
    'g.sys.db.updateById': '/examples/sys/db/updateById.html',
    'updateMany': '/examples/sys/db/updateMany.html',
    'db.updateMany': '/examples/sys/db/updateMany.html',
    'sys.db.updateMany': '/examples/sys/db/updateMany.html',
    'g.sys.db.updateMany': '/examples/sys/db/updateMany.html',
    // g.sys.cache
    'cache': '/examples/sys/cache/cache.html',
    'sys.cache': '/examples/sys/cache/cache.html',
    'g.sys.cache': '/examples/sys/cache/cache.html',
    'contentType': '/examples/res/contentType/contentType.html',
    'res.contentType': '/examples/res/contentType/contentType.html',
    'g.res.contentType': '/examples/res/contentType/contentType.html',
    'EContentType': '/examples/res/contentType/contentType.html',
    'T.EContentType': '/examples/res/contentType/contentType.html',
    'lodash': 'https://lodash.com/docs/4.17.15',
    'sort': '/docs/apis/instance-apis/get-all/#sort.html',
    'limit': '/docs/apis/instance-apis/get-all/#limit.html',
    'skip': '/docs/apis/instance-apis/get-all/#skip.html',
    'select': '/docs/apis/instance-apis/get-all/#select.html',
    'authTokenInfo': '/examples/sys/settings/authToken.html.html',
    'EAuthtokenType': '/examples/sys/settings/authToken.html',
    'EAuthTokenType.AM': '/examples/sys/settings/authToken.html',
    'EAuthTokenType.AM_DB': '/examples/sys/settings/authToken.html',
    'EAuthTokenType.AWS': '/examples/sys/settings/authToken.html',
    'EAuthTokenType.AZURE': '/examples/sys/settings/authToken.html',
    'EAuthTokenType.GOOGLE': '/examples/sys/settings/authToken.html',
    'schema': '/docs/schema/schema.html'
};
class Main {
    processEventData(eventData) {
        var _a;
        let selectedText = eventData.selectedText;
        let selectedTextLowerCase = ((_a = eventData === null || eventData === void 0 ? void 0 : eventData.selectedText) === null || _a === void 0 ? void 0 : _a.toLowerCase()) || '';
        let textMapUrl = textMap[selectedText];
        if (!textMapUrl)
            textMapUrl = textMap[selectedTextLowerCase];
        if (eventData.hideHeaderFooter) {
            textMapUrl += `?hideHeaderFooter=true`;
        }
        if (eventData.type === EDocsEventType.TEXT_SELECTED || eventData.type === EDocsEventType.INSERT_CODE) {
            if (textMapUrl) {
                if (textMapUrl != undefined && textMapUrl.startsWith('http'))
                    window.location.href = textMapUrl;
                else if (eventData.docsHostPort != undefined)
                    window.location.href = eventData.docsHostPort + textMapUrl;
            }
        }
    }
}
let temp = new Main();
window.addEventListener('message', event => {
    const origin = event.origin;
    const eventData = event.data;
    if (eventData.isAngularDevTools)
        return;
    temp.processEventData(eventData);
});
// ==== Send back to parent ====
// The copy button of a code block : Material adds it when the block comes into view (content.lazy in mkdocs.yml), or
// when its tab is picked. One listener on the document hears the buttons of every block, whenever they came.
document.addEventListener('click', function (event) {
    var _a, _b;
    const element = (_b = (_a = event.target) === null || _a === void 0 ? void 0 : _a.closest) === null || _b === void 0 ? void 0 : _b.call(_a, '.md-clipboard');
    if (!element)
        return;
    let parentElement = element.parentElement;
    if (parentElement && parentElement.innerText && parentElement.innerText.trim()) {
        hidePlusIconInCode(parentElement, 'none');
        parent.postMessage({
            type: EDocsEventType.TEXT_COPIED,
            selectedText: parentElement.innerText.trim(),
        }, '*');
        hidePlusIconInCode(parentElement, 'initial');
    }
});
function hidePlusIconInCode(element, display) {
    Array.from(document.getElementsByClassName("c1")).forEach((item) => {
        item.style.display = display;
    });
}
function hideContent() {
    document.getElementsByTagName('header')[0] && document.getElementsByTagName('header')[0].remove();
    document.getElementsByTagName('footer')[0] && document.getElementsByTagName('footer')[0].remove();
    const navs = document.getElementsByTagName('nav');
    for (const nav of navs) {
        const navHtml = nav;
        if (navHtml.classList.contains('md-tabs'))
            nav.remove();
    }
}
if (location.search.indexOf('hideHeaderFooter=true') >= 0)
    hideContent();
document.getElementsByTagName('body')[0].onload = () => {
    // document.getElementById('idOverlayDiv')[0].remove();
    if (location.search.indexOf('hideHeaderFooter=true') >= 0)
        hideContent();
};
// const div = document.createElement("div")
// div.setAttribute("id", "idOverlayDiv");
// document.getElementsByTagName('body')[0].appendChild(div);
// ==== Send back to parent end ====
// ==== Page tools : Copy as Markdown (the .md twin of the page, written by build/Build.ts) ====
function initPageTools() {
    const bar = document.querySelector('.am-page-tools');
    if (!bar)
        return;
    const mdUrl = bar.getAttribute('data-md-url') || '';
    const copyBtn = bar.querySelector('[data-am-tool="copy"]');
    if (!copyBtn || !mdUrl)
        return;
    const label = copyBtn.lastChild;
    const originalText = label ? label.textContent : '';
    const done = (text, ok) => {
        if (label)
            label.textContent = text;
        if (ok)
            copyBtn.classList.add('is-done');
        setTimeout(() => {
            if (label)
                label.textContent = originalText;
            copyBtn.classList.remove('is-done');
        }, 2200);
    };
    // View Markdown is a button which opens the twin : a link to a .md file let Google find it, and Google counted each
    // twin as a page it does not index (Search Console, 24 Dec 2026).
    const view = bar.querySelector('[data-am-tool="view"]');
    if (view)
        view.addEventListener('click', () => window.open(mdUrl, '_blank', 'noopener'));
    copyBtn.addEventListener('click', async () => {
        try {
            const res = await fetch(mdUrl, { cache: 'no-cache' });
            if (!res.ok)
                throw new Error(String(res.status));
            const text = await res.text();
            await navigator.clipboard.writeText(text);
            done('Copied', true);
        }
        catch (e) {
            // No Markdown twin (local preview) or no clipboard : copy the plain text of the page instead.
            try {
                const article = document.querySelector('article.md-content__inner');
                const clone = article.cloneNode(true);
                Array.from(clone.querySelectorAll('.am-page-tools, .md-source-file, .md-content__button, nav, .headerlink')).forEach(el => el.remove());
                await navigator.clipboard.writeText(clone.innerText.trim());
                done('Copied as text', true);
            }
            catch (e2) {
                done('Not available', false);
            }
        }
    });
}
if (document.readyState === 'loading')
    document.addEventListener('DOMContentLoaded', initPageTools);
else
    initPageTools();
// ==== Page tools end ====
// ==== Sidebar cards : theme-overrides.css draws the card on the scroll box of each sidebar. Material sets that box's
// height inline (the room left in the window) ; it is copied to --am-sidebar-h, which the CSS uses as a max-height,
// so the card around a short list stays short. ====
function initSidebarHeights() {
    Array.from(document.querySelectorAll('.md-sidebar__scrollwrap')).forEach(wrap => {
        const sidebar = wrap.parentElement;
        if (!sidebar)
            return;
        const sync = () => {
            const height = wrap.style.height;
            if (sidebar.style.getPropertyValue('--am-sidebar-h') === height)
                return;
            if (height)
                sidebar.style.setProperty('--am-sidebar-h', height);
            else
                sidebar.style.removeProperty('--am-sidebar-h');
        };
        sync();
        new MutationObserver(sync).observe(wrap, { attributes: true, attributeFilter: ['style'] });
    });
}
if (document.readyState === 'loading')
    document.addEventListener('DOMContentLoaded', initSidebarHeights);
else
    initSidebarHeights();
// ==== Sidebar cards end ====
// ==== Side panels : Cmd/Ctrl + \ or the "Hide panels" button of the page tool bar hides the left nav and the table of
// contents, and shows them again. The choice is kept for the next pages : main.html sets the class again before the
// first paint. theme-overrides.css does the hiding, on wide screens only (below 60em both panels are in the drawer). ====
const panelsStorageKey = 'am.panels';
const panelsHiddenClass = 'am-panels-hidden';
function setPanelsHidden(hidden) {
    document.documentElement.classList.toggle(panelsHiddenClass, hidden);
    Array.from(document.querySelectorAll('[data-am-tool="panels"]')).forEach(btn => btn.setAttribute('aria-pressed', String(hidden)));
    try {
        if (hidden)
            localStorage.setItem(panelsStorageKey, 'hidden');
        else
            localStorage.removeItem(panelsStorageKey);
    }
    catch (e) {
        // Private window or blocked storage : the choice lasts for this page only.
    }
    // Material sizes the sidebars from the window : let it measure them again now that they are back.
    window.dispatchEvent(new Event('resize'));
}
function togglePanels() {
    setPanelsHidden(!document.documentElement.classList.contains(panelsHiddenClass));
}
function initPanelToggle() {
    const hidden = document.documentElement.classList.contains(panelsHiddenClass);
    Array.from(document.querySelectorAll('[data-am-tool="panels"]')).forEach(btn => {
        btn.setAttribute('aria-pressed', String(hidden));
        btn.addEventListener('click', togglePanels);
    });
}
document.addEventListener('keydown', (e) => {
    if (!(e.metaKey || e.ctrlKey) || e.altKey || e.shiftKey)
        return;
    if (e.key !== '\\' && e.code !== 'Backslash')
        return;
    if (!window.matchMedia('(min-width: 60em)').matches)
        return;
    e.preventDefault();
    togglePanels();
});
if (document.readyState === 'loading')
    document.addEventListener('DOMContentLoaded', initPanelToggle);
else
    initPanelToggle();
// ==== Side panels end ====
