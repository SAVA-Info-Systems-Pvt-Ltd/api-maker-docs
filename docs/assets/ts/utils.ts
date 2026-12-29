declare let $: any;

enum EDocsEventType {
    TEXT_SELECTED = 'TEXT_SELECTED',
    TEXT_COPIED = 'TEXT_COPIED',
    INSERT_CODE = 'INSERT_CODE',
}

interface IDocsEventData {
    type: EDocsEventType;
    selectedText: string;
    docsHostPort?: string;
    hideHeaderFooter?: boolean;
}

const textMap = {
    'getall': '/examples/sys/db/getAll.html',

    // g.sys.system
    'system': '/examples/sys/system/system.html',
    'sys.system': '/examples/sys/system/system.html',
    'g.sys.system': '/examples/sys/system/system.html',

    'encrypt': '/docs/apis-all/system-apis/system-generated-encrypt-data-api.html#from-code',
    'system.encrypt': '/docs/apis-all/system-apis/system-generated-encrypt-data-api.html#from-code',
    'sys.system.encrypt': '/docs/apis-all/system-apis/system-generated-encrypt-data-api.html#from-code',
    'g.sys.system.encrypt': '/docs/apis-all/system-apis/system-generated-encrypt-data-api.html#from-code',

    'decrypt': '/docs/apis-all/system-apis/system-generated-decrypt-data-api.html#from-code',
    'system.decrypt': '/docs/apis-all/system-apis/system-generated-decrypt-data-api.html#from-code',
    'sys.system.decrypt': '/docs/apis-all/system-apis/system-generated-decrypt-data-api.html#from-code',
    'g.sys.system.decrypt': '/docs/apis-all/system-apis/system-generated-decrypt-data-api.html#from-code',

    'hash': '/docs/apis-all/system-apis/system-generated-hash-data-api.html#look-up-a-hashed-column',
    'system.hash': '/docs/apis-all/system-apis/system-generated-hash-data-api.html#look-up-a-hashed-column',
    'sys.system.hash': '/docs/apis-all/system-apis/system-generated-hash-data-api.html#look-up-a-hashed-column',
    'g.sys.system.hash': '/docs/apis-all/system-apis/system-generated-hash-data-api.html#look-up-a-hashed-column',

    'getToken': '/docs/apis-all/system-apis/system-generated-token-api.html#from-code',
    'system.getToken': '/docs/apis-all/system-apis/system-generated-token-api.html#from-code',
    'sys.system.getToken': '/docs/apis-all/system-apis/system-generated-token-api.html#from-code',
    'g.sys.system.getToken': '/docs/apis-all/system-apis/system-generated-token-api.html#from-code',

    'callExternalApi': '/examples/sys/system/callExternalApi.html',
    'system.callExternalApi': '/examples/sys/system/callExternalApi.html',
    'sys.system.callExternalApi': '/examples/sys/system/callExternalApi.html',
    'g.sys.system.callExternalApi': '/examples/sys/system/callExternalApi.html',

    'getSecret': '/docs/apis-all/system-apis/system-generated-get-secret-by-name-api.html#from-code',
    'system.getSecret': '/docs/apis-all/system-apis/system-generated-get-secret-by-name-api.html#from-code',
    'sys.system.getSecret': '/docs/apis-all/system-apis/system-generated-get-secret-by-name-api.html#from-code',
    'g.sys.system.getSecret': '/docs/apis-all/system-apis/system-generated-get-secret-by-name-api.html#from-code',

    'getKey': '/docs/apis-all/system-apis/system-generated-get-redis-key-api.html#from-code',
    'cache.getKey': '/docs/apis-all/system-apis/system-generated-get-redis-key-api.html#from-code',
    'sys.cache.getKey': '/docs/apis-all/system-apis/system-generated-get-redis-key-api.html#from-code',
    'g.sys.cache.getKey': '/docs/apis-all/system-apis/system-generated-get-redis-key-api.html#from-code',

    'setKey': '/docs/apis-all/system-apis/system-generated-set-redis-key-api.html#from-code',
    'cache.setKey': '/docs/apis-all/system-apis/system-generated-set-redis-key-api.html#from-code',
    'sys.cache.setKey': '/docs/apis-all/system-apis/system-generated-set-redis-key-api.html#from-code',
    'g.sys.cache.setKey': '/docs/apis-all/system-apis/system-generated-set-redis-key-api.html#from-code',

    'removeKey': '/docs/apis-all/system-apis/system-generated-remove-redis-key-api.html#from-code',
    'cache.removeKey': '/docs/apis-all/system-apis/system-generated-remove-redis-key-api.html#from-code',
    'sys.cache.removeKey': '/docs/apis-all/system-apis/system-generated-remove-redis-key-api.html#from-code',
    'g.sys.cache.removeKey': '/docs/apis-all/system-apis/system-generated-remove-redis-key-api.html#from-code',

    'resetCacheDB': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html#from-code',
    'cache.resetCacheDB': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html#from-code',
    'sys.cache.resetCacheDB': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html#from-code',
    'g.sys.cache.resetCacheDB': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-db-api.html#from-code',

    'resetCacheCustomApis': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html#from-code',
    'cache.resetCacheCustomApis': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html#from-code',
    'sys.cache.resetCacheCustomApis': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html#from-code',
    'g.sys.cache.resetCacheCustomApis': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-custom-api.html#from-code',

    'resetCacheSystemApis': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html#from-code',
    'cache.resetCacheSystemApis': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html#from-code',
    'sys.cache.resetCacheSystemApis': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html#from-code',
    'g.sys.cache.resetCacheSystemApis': '/docs/apis-all/system-apis/system-generated-reset-redis-cache-system-api.html#from-code',

    'getTableMeta': '/docs/apis-all/system-apis/system-generated-get-table-meta-api.html#from-code',
    'system.getTableMeta': '/docs/apis-all/system-apis/system-generated-get-table-meta-api.html#from-code',
    'sys.system.getTableMeta': '/docs/apis-all/system-apis/system-generated-get-table-meta-api.html#from-code',
    'g.sys.system.getTableMeta': '/docs/apis-all/system-apis/system-generated-get-table-meta-api.html#from-code',

    'emitEvent': '/docs/apis-all/system-apis/system-generated-emit-event-api.html#from-code',
    'system.emitEvent': '/docs/apis-all/system-apis/system-generated-emit-event-api.html#from-code',
    'sys.system.emitEvent': '/docs/apis-all/system-apis/system-generated-emit-event-api.html#from-code',
    'g.sys.system.emitEvent': '/docs/apis-all/system-apis/system-generated-emit-event-api.html#from-code',

    'emitEventWS': '/docs/apis-all/system-apis/system-generated-emit-event-ws-api.html#from-code',
    'system.emitEventWS': '/docs/apis-all/system-apis/system-generated-emit-event-ws-api.html#from-code',
    'sys.system.emitEventWS': '/docs/apis-all/system-apis/system-generated-emit-event-ws-api.html#from-code',
    'g.sys.system.emitEventWS': '/docs/apis-all/system-apis/system-generated-emit-event-ws-api.html#from-code',

    'isValidDataForTable': '/docs/apis-all/system-apis/system-generated-is-valid-data-for-table-api.html#from-code',
    'system.isValidDataForTable': '/docs/apis-all/system-apis/system-generated-is-valid-data-for-table-api.html#from-code',
    'sys.system.isValidDataForTable': '/docs/apis-all/system-apis/system-generated-is-valid-data-for-table-api.html#from-code',
    'g.sys.system.isValidDataForTable': '/docs/apis-all/system-apis/system-generated-is-valid-data-for-table-api.html#from-code',

    'isValidDataForCustomAPI': '/docs/apis-all/system-apis/system-generated-is-valid-data-for-custom-api.html#from-code',
    'system.isValidDataForCustomAPI': '/docs/apis-all/system-apis/system-generated-is-valid-data-for-custom-api.html#from-code',
    'sys.system.isValidDataForCustomAPI': '/docs/apis-all/system-apis/system-generated-is-valid-data-for-custom-api.html#from-code',
    'g.sys.system.isValidDataForCustomAPI': '/docs/apis-all/system-apis/system-generated-is-valid-data-for-custom-api.html#from-code',

    'executeQuery': '/examples/sys/system/executeQuery.html',
    'system.executeQuery': '/examples/sys/system/executeQuery.html',
    'sys.system.executeQuery': '/examples/sys/system/executeQuery.html',
    'g.sys.system.executeQuery': '/examples/sys/system/executeQuery.html',


    // g.sys.system : more methods
    'createIndexes': '/docs/apis-all/system-apis/system-generated-create-indexes-api.html#from-code',
    'system.createIndexes': '/docs/apis-all/system-apis/system-generated-create-indexes-api.html#from-code',
    'sys.system.createIndexes': '/docs/apis-all/system-apis/system-generated-create-indexes-api.html#from-code',
    'g.sys.system.createIndexes': '/docs/apis-all/system-apis/system-generated-create-indexes-api.html#from-code',
    'dropIndexes': '/docs/apis-all/system-apis/system-generated-drop-indexes-api.html#from-code',
    'system.dropIndexes': '/docs/apis-all/system-apis/system-generated-drop-indexes-api.html#from-code',
    'sys.system.dropIndexes': '/docs/apis-all/system-apis/system-generated-drop-indexes-api.html#from-code',
    'g.sys.system.dropIndexes': '/docs/apis-all/system-apis/system-generated-drop-indexes-api.html#from-code',
    'getIndexes': '/docs/apis-all/system-apis/system-generated-get-indexes-api.html#from-code',
    'system.getIndexes': '/docs/apis-all/system-apis/system-generated-get-indexes-api.html#from-code',
    'sys.system.getIndexes': '/docs/apis-all/system-apis/system-generated-get-indexes-api.html#from-code',
    'g.sys.system.getIndexes': '/docs/apis-all/system-apis/system-generated-get-indexes-api.html#from-code',
    'multiTenantInstanceUpdated': '/docs/apis-all/system-apis/system-generated-multi-tenant-instance-updated-api.html#from-code',
    'system.multiTenantInstanceUpdated': '/docs/apis-all/system-apis/system-generated-multi-tenant-instance-updated-api.html#from-code',
    'sys.system.multiTenantInstanceUpdated': '/docs/apis-all/system-apis/system-generated-multi-tenant-instance-updated-api.html#from-code',
    'g.sys.system.multiTenantInstanceUpdated': '/docs/apis-all/system-apis/system-generated-multi-tenant-instance-updated-api.html#from-code',
    // The list form of the native languages (multi_tenant_instances_updated, MultiTenantInstancesUpdated)
    'multiTenantInstancesUpdated': '/docs/apis-all/system-apis/system-generated-multi-tenant-instance-updated-api.html#from-code',
    'isValidConnectionString': '/docs/apis-all/system-apis/system-generated-is-valid-connection-string-api.html#from-code',
    'system.isValidConnectionString': '/docs/apis-all/system-apis/system-generated-is-valid-connection-string-api.html#from-code',
    'sys.system.isValidConnectionString': '/docs/apis-all/system-apis/system-generated-is-valid-connection-string-api.html#from-code',
    'g.sys.system.isValidConnectionString': '/docs/apis-all/system-apis/system-generated-is-valid-connection-string-api.html#from-code',
    'getLock': '/docs/features/locks.html#take-a-lock-give-it-back',
    'system.getLock': '/docs/features/locks.html#take-a-lock-give-it-back',
    'sys.system.getLock': '/docs/features/locks.html#take-a-lock-give-it-back',
    'g.sys.system.getLock': '/docs/features/locks.html#take-a-lock-give-it-back',
    'releaseLock': '/docs/features/locks.html#take-a-lock-give-it-back',
    'system.releaseLock': '/docs/features/locks.html#take-a-lock-give-it-back',
    'sys.system.releaseLock': '/docs/features/locks.html#take-a-lock-give-it-back',
    'g.sys.system.releaseLock': '/docs/features/locks.html#take-a-lock-give-it-back',
    'rateLimit': '/docs/features/rate-limiting.html#limits-from-code',
    'system.rateLimit': '/docs/features/rate-limiting.html#limits-from-code',
    'sys.system.rateLimit': '/docs/features/rate-limiting.html#limits-from-code',
    'g.sys.system.rateLimit': '/docs/features/rate-limiting.html#limits-from-code',
    'rateLimitStatus': '/docs/features/rate-limiting.html#limits-from-code',
    'system.rateLimitStatus': '/docs/features/rate-limiting.html#limits-from-code',
    'sys.system.rateLimitStatus': '/docs/features/rate-limiting.html#limits-from-code',
    'g.sys.system.rateLimitStatus': '/docs/features/rate-limiting.html#limits-from-code',
    'resetRateLimit': '/docs/features/rate-limiting.html#limits-from-code',
    'system.resetRateLimit': '/docs/features/rate-limiting.html#limits-from-code',
    'sys.system.resetRateLimit': '/docs/features/rate-limiting.html#limits-from-code',
    'g.sys.system.resetRateLimit': '/docs/features/rate-limiting.html#limits-from-code',
    'applyRecordedChanges': '/docs/features/database-migration.html#recorded-changes',
    'system.applyRecordedChanges': '/docs/features/database-migration.html#recorded-changes',
    'sys.system.applyRecordedChanges': '/docs/features/database-migration.html#recorded-changes',
    'g.sys.system.applyRecordedChanges': '/docs/features/database-migration.html#recorded-changes',
    // g.sys.test (test cases)
    'runCustomApi': '/docs/test-cases/test-cases.html#testing-a-custom-api',
    'test.runCustomApi': '/docs/test-cases/test-cases.html#testing-a-custom-api',
    'sys.test.runCustomApi': '/docs/test-cases/test-cases.html#testing-a-custom-api',
    'g.sys.test.runCustomApi': '/docs/test-cases/test-cases.html#testing-a-custom-api',
    'mock': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'test.mock': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'sys.test.mock': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'g.sys.test.mock': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'clearMocks': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'test.clearMocks': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'sys.test.clearMocks': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'g.sys.test.clearMocks': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'calls': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'test.calls': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'sys.test.calls': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'g.sys.test.calls': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'sys.test': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    'g.sys.test': '/docs/test-cases/test-cases.html#mocks-in-the-code',
    // g.logger
    'log': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'logger.log': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'g.logger.log': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'debug': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'logger.debug': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'g.logger.debug': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'info': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'logger.info': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'g.logger.info': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'warn': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'logger.warn': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'g.logger.warn': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'error': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'logger.error': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'g.logger.error': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'logger': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    'g.logger': '/docs/pre-defined-terms/global-object-g.html#glogger-and-gshared',
    // g.req
    'req': '/examples/req/req.html',
    'g.req': '/examples/req/req.html',
    'body': '/examples/req/req.html#body',
    'req.body': '/examples/req/req.html#body',
    'g.req.body': '/examples/req/req.html#body',
    'headers': '/examples/req/req.html#headers',
    'req.headers': '/examples/req/req.html#headers',
    'g.req.headers': '/examples/req/req.html#headers',
    'params': '/examples/req/req.html#params',
    'req.params': '/examples/req/req.html#params',
    'g.req.params': '/examples/req/req.html#params',
    'eventData': '/examples/req/req.html#event-data',
    'req.eventData': '/examples/req/req.html#event-data',
    'g.req.eventData': '/examples/req/req.html#event-data',
    'auth': '/examples/req/auth/auth.html',
    'req.auth': '/examples/req/auth/auth.html',
    'g.req.auth': '/examples/req/auth/auth.html',
    // g.res
    'res': '/examples/res/res.html',
    'g.res': '/examples/res/res.html',
    'output': '/examples/res/res.html#output',
    'res.output': '/examples/res/res.html#output',
    'g.res.output': '/examples/res/res.html#output',
    'statusCode': '/examples/res/res.html#status-code',
    'res.statusCode': '/examples/res/res.html#status-code',
    'g.res.statusCode': '/examples/res/res.html#status-code',
    'errors': '/examples/res/res.html#errors',
    'res.errors': '/examples/res/res.html#errors',
    'g.res.errors': '/examples/res/res.html#errors',
    'warnings': '/examples/res/res.html#warnings',
    'res.warnings': '/examples/res/res.html#warnings',
    'g.res.warnings': '/examples/res/res.html#warnings',
    'res.shared': '/examples/res/res.html#shared',
    'g.res.shared': '/examples/res/res.html#shared',
    'g.shared': '/examples/shared/globalShared.html',
    'shared': '/examples/shared/globalShared.html',

    // g and g.sys : the global object, and the APIs at hand in code
    'g': '/docs/pre-defined-terms/global-object-g.html',
    'sys': '/docs/pre-defined-terms/global-object-g.html#gsys',
    'g.sys': '/docs/pre-defined-terms/global-object-g.html#gsys',
    'db': '/docs/pre-defined-terms/global-object-g.html#gsys',
    'sys.db': '/docs/pre-defined-terms/global-object-g.html#gsys',
    'g.sys.db': '/docs/pre-defined-terms/global-object-g.html#gsys',
    'test': '/docs/test-cases/test-cases.html#mocks-in-the-code',

    // g.sys.db.gen

    'aggregateGen': '/examples/sys/db/aggregate.html#without-a-schema',
    'gen.aggregateGen': '/examples/sys/db/aggregate.html#without-a-schema',
    'db.gen.aggregateGen': '/examples/sys/db/aggregate.html#without-a-schema',
    'sys.db.gen.aggregateGen': '/examples/sys/db/aggregate.html#without-a-schema',
    'g.sys.db.gen.aggregateGen': '/examples/sys/db/aggregate.html#without-a-schema',

    'arrayOperationsGen': '/examples/sys/db/arrayOperations.html#without-a-schema',
    'gen.arrayOperationsGen': '/examples/sys/db/arrayOperations.html#without-a-schema',
    'db.gen.arrayOperationsGen': '/examples/sys/db/arrayOperations.html#without-a-schema',
    'sys.db.gen.arrayOperationsGen': '/examples/sys/db/arrayOperations.html#without-a-schema',
    'g.sys.db.gen.arrayOperationsGen': '/examples/sys/db/arrayOperations.html#without-a-schema',

    'countGen': '/examples/sys/db/count.html#without-a-schema',
    'gen.countGen': '/examples/sys/db/count.html#without-a-schema',
    'db.gen.countGen': '/examples/sys/db/count.html#without-a-schema',
    'sys.db.gen.countGen': '/examples/sys/db/count.html#without-a-schema',
    'g.sys.db.gen.countGen': '/examples/sys/db/count.html#without-a-schema',

    'distinctGen': '/examples/sys/db/distinct.html#without-a-schema',
    'gen.distinctGen': '/examples/sys/db/distinct.html#without-a-schema',
    'db.gen.distinctGen': '/examples/sys/db/distinct.html#without-a-schema',
    'sys.db.gen.distinctGen': '/examples/sys/db/distinct.html#without-a-schema',
    'g.sys.db.gen.distinctGen': '/examples/sys/db/distinct.html#without-a-schema',

    'distinctQueryGen': '/examples/sys/db/distinctQuery.html#without-a-schema',
    'gen.distinctQueryGen': '/examples/sys/db/distinctQuery.html#without-a-schema',
    'db.gen.distinctQueryGen': '/examples/sys/db/distinctQuery.html#without-a-schema',
    'sys.db.gen.distinctQueryGen': '/examples/sys/db/distinctQuery.html#without-a-schema',
    'g.sys.db.gen.distinctQueryGen': '/examples/sys/db/distinctQuery.html#without-a-schema',

    'getAllGen': '/examples/sys/db/getAll.html#without-a-schema',
    'gen.getAllGen': '/examples/sys/db/getAll.html#without-a-schema',
    'db.gen.getAllGen': '/examples/sys/db/getAll.html#without-a-schema',
    'sys.db.gen.getAllGen': '/examples/sys/db/getAll.html#without-a-schema',
    'g.sys.db.gen.getAllGen': '/examples/sys/db/getAll.html#without-a-schema',

    'getAllByStreamGen': '/examples/sys/db/getAllByStream.html#without-a-schema',
    'gen.getAllByStreamGen': '/examples/sys/db/getAllByStream.html#without-a-schema',
    'db.gen.getAllByStreamGen': '/examples/sys/db/getAllByStream.html#without-a-schema',
    'sys.db.gen.getAllByStreamGen': '/examples/sys/db/getAllByStream.html#without-a-schema',
    'g.sys.db.gen.getAllByStreamGen': '/examples/sys/db/getAllByStream.html#without-a-schema',

    'getByIdGen': '/examples/sys/db/getById.html#without-a-schema',
    'gen.getByIdGen': '/examples/sys/db/getById.html#without-a-schema',
    'db.gen.getByIdGen': '/examples/sys/db/getById.html#without-a-schema',
    'sys.db.gen.getByIdGen': '/examples/sys/db/getById.html#without-a-schema',
    'g.sys.db.gen.getByIdGen': '/examples/sys/db/getById.html#without-a-schema',

    'masterSaveGen': '/examples/sys/db/masterSave.html#without-a-schema',
    'gen.masterSaveGen': '/examples/sys/db/masterSave.html#without-a-schema',
    'db.gen.masterSaveGen': '/examples/sys/db/masterSave.html#without-a-schema',
    'sys.db.gen.masterSaveGen': '/examples/sys/db/masterSave.html#without-a-schema',
    'g.sys.db.gen.masterSaveGen': '/examples/sys/db/masterSave.html#without-a-schema',

    'queryGen': '/examples/sys/db/query.html#without-a-schema',
    'gen.queryGen': '/examples/sys/db/query.html#without-a-schema',
    'db.gen.queryGen': '/examples/sys/db/query.html#without-a-schema',
    'sys.db.gen.queryGen': '/examples/sys/db/query.html#without-a-schema',
    'g.sys.db.gen.queryGen': '/examples/sys/db/query.html#without-a-schema',

    'queryByStreamGen': '/examples/sys/db/queryByStream.html#without-a-schema',
    'gen.queryByStreamGen': '/examples/sys/db/queryByStream.html#without-a-schema',
    'db.gen.queryByStreamGen': '/examples/sys/db/queryByStream.html#without-a-schema',
    'sys.db.gen.queryByStreamGen': '/examples/sys/db/queryByStream.html#without-a-schema',
    'g.sys.db.gen.queryByStreamGen': '/examples/sys/db/queryByStream.html#without-a-schema',

    'removeByIdGen': '/examples/sys/db/removeById.html#without-a-schema',
    'gen.removeByIdGen': '/examples/sys/db/removeById.html#without-a-schema',
    'db.gen.removeByIdGen': '/examples/sys/db/removeById.html#without-a-schema',
    'sys.db.gen.removeByIdGen': '/examples/sys/db/removeById.html#without-a-schema',
    'g.sys.db.gen.removeByIdGen': '/examples/sys/db/removeById.html#without-a-schema',

    'removeByQueryGen': '/examples/sys/db/removeByQuery.html#without-a-schema',
    'gen.removeByQueryGen': '/examples/sys/db/removeByQuery.html#without-a-schema',
    'db.gen.removeByQueryGen': '/examples/sys/db/removeByQuery.html#without-a-schema',
    'sys.db.gen.removeByQueryGen': '/examples/sys/db/removeByQuery.html#without-a-schema',
    'g.sys.db.gen.removeByQueryGen': '/examples/sys/db/removeByQuery.html#without-a-schema',

    'replaceByIdGen': '/examples/sys/db/replaceById.html#without-a-schema',
    'gen.replaceByIdGen': '/examples/sys/db/replaceById.html#without-a-schema',
    'db.gen.replaceByIdGen': '/examples/sys/db/replaceById.html#without-a-schema',
    'sys.db.gen.replaceByIdGen': '/examples/sys/db/replaceById.html#without-a-schema',
    'g.sys.db.gen.replaceByIdGen': '/examples/sys/db/replaceById.html#without-a-schema',

    'saveSingleOrMultipleGen': '/examples/sys/db/saveSingleOrMultiple.html#without-a-schema',
    'gen.saveSingleOrMultipleGen': '/examples/sys/db/saveSingleOrMultiple.html#without-a-schema',
    'db.gen.saveSingleOrMultipleGen': '/examples/sys/db/saveSingleOrMultiple.html#without-a-schema',
    'sys.db.gen.saveSingleOrMultipleGen': '/examples/sys/db/saveSingleOrMultiple.html#without-a-schema',
    'g.sys.db.gen.saveSingleOrMultipleGen': '/examples/sys/db/saveSingleOrMultiple.html#without-a-schema',

    'updateByIdGen': '/examples/sys/db/updateById.html#without-a-schema',
    'gen.updateByIdGen': '/examples/sys/db/updateById.html#without-a-schema',
    'db.gen.updateByIdGen': '/examples/sys/db/updateById.html#without-a-schema',
    'sys.db.gen.updateByIdGen': '/examples/sys/db/updateById.html#without-a-schema',
    'g.sys.db.gen.updateByIdGen': '/examples/sys/db/updateById.html#without-a-schema',

    'updateManyGen': '/examples/sys/db/updateMany.html#without-a-schema',
    'gen.updateManyGen': '/examples/sys/db/updateMany.html#without-a-schema',
    'db.gen.updateManyGen': '/examples/sys/db/updateMany.html#without-a-schema',
    'sys.db.gen.updateManyGen': '/examples/sys/db/updateMany.html#without-a-schema',
    'g.sys.db.gen.updateManyGen': '/examples/sys/db/updateMany.html#without-a-schema',


    // g.sys.db
    'gen': '/examples/sys/db/getAll.html#without-a-schema',
    'db.gen': '/examples/sys/db/getAll.html#without-a-schema',
    'sys.db.gen': '/examples/sys/db/getAll.html#without-a-schema',
    'g.sys.db.gen': '/examples/sys/db/getAll.html#without-a-schema',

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

    'APIs': '/docs/apis-all/overview.html',
    'Instance APIs Schema': '/docs/apis-all/overview.html',
    'Instance APIs Generated': '/docs/apis-all/overview.html',
    'System APIs': '/examples/sys/system/system.html',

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
    'db.queryByStream': '/examples/sys/db/queryByStream.html',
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

    'cache': '/docs/apis-all/system-apis/system-generated-get-redis-key-api.html#from-code',
    'sys.cache': '/docs/apis-all/system-apis/system-generated-get-redis-key-api.html#from-code',
    'g.sys.cache': '/docs/apis-all/system-apis/system-generated-get-redis-key-api.html#from-code',

    'contentType': '/examples/res/res.html#content-types',
    'res.contentType': '/examples/res/res.html#content-types',
    'g.res.contentType': '/examples/res/res.html#content-types',
    'EContentType': '/examples/res/res.html#content-types',
    'T.EContentType': '/examples/res/res.html#content-types',


    'lodash': 'https://lodash.com/docs/4.17.15',
    'sort': '/docs/apis-all/query-params/query-params.html#sort',
    'limit': '/docs/apis-all/query-params/query-params.html#limit',
    'skip': '/docs/apis-all/query-params/query-params.html#skip',
    'select': '/docs/apis-all/query-params/select.html',

    'authTokenInfo': '/docs/authorization/AMDB.html',
    'EAuthtokenType': '/docs/authorization/AMDB.html',
    'EAuthTokenType.AM': '/docs/authorization/AMApiUser.html',
    'EAuthTokenType.AM_DB': '/docs/authorization/AMDB.html',
    'EAuthTokenType.AWS': '/docs/authorization/sign-in-providers.html#aws',
    'EAuthTokenType.AZURE': '/docs/authorization/sign-in-providers.html#azure',
    'EAuthTokenType.GOOGLE': '/docs/authorization/sign-in-providers.html#google',

    'schema': '/docs/schema/schema.html'
};


let textMapByLooseName: { [key: string]: string };

/**
 * A name as every language writes it : lower case, without `_`, `.` between the parts. So `is_valid_connection_string`
 * (Python, Rust), `IsValidConnectionString` (Go, C#), `$g->sys->system` (PHP) find the entry of the TypeScript name.
 */
function looseName(text: string): string {
    return text.replace(/->|::/g, '.').replace(/^\$/, '').replace(/_/g, '').toLowerCase();
}

/** The same map by loose names : the first entry of a name wins, so an exact match keeps its page. */
function textMapLoose(): { [key: string]: string } {
    if (!textMapByLooseName) {
        textMapByLooseName = Object.create(null);
        for (const key of Object.keys(textMap)) {
            const loose = looseName(key);
            if (!Object.prototype.hasOwnProperty.call(textMapByLooseName, loose)) textMapByLooseName[loose] = textMap[key];
        }
    }
    return textMapByLooseName;
}

/**
 * The other forms of a method in the native languages, which open the page of the method : the list form
 * (getSecrets, isValidConnectionStrings, resetCacheDBs), the whole answer (runCustomApiFull), a key of its own
 * (encryptWith), several tables or tenants (getIndexesOfMany, resetCacheCustomApisOfTenant).
 */
const NATIVE_SUFFIXES = ['full', 'ofmany', 'oftenant', 'with', 's'];

/** The page of a selected name : the exact name first, then its loose name, then without the suffixes of the native forms. */
function textMapUrlOf(selectedText: string): string | undefined {
    if (Object.prototype.hasOwnProperty.call(textMap, selectedText)) return textMap[selectedText];
    const loose = textMapLoose();
    let names = [looseName(selectedText)];
    // At most two suffixes go : resetCacheCustomApisOfTenant -> resetCacheCustomApis is found first.
    for (let round = 0; round < 3 && names.length; round++) {
        const next: string[] = [];
        for (const name of names) {
            if (name && Object.prototype.hasOwnProperty.call(loose, name)) return loose[name];
            for (const suffix of NATIVE_SUFFIXES) if (name.endsWith(suffix) && name.length - suffix.length >= 3) next.push(name.slice(0, -suffix.length));
        }
        names = next;
    }
    return undefined;
}

class Main {
    processEventData(eventData: IDocsEventData) {
        // A double click selects a word, maybe with spaces around it : the name of a method, in any case and language.
        let selectedText = (eventData?.selectedText || '').trim();
        let textMapUrl = textMapUrlOf(selectedText);
        // The query goes before the #anchor of a section, and only on a page which was found
        if (textMapUrl && eventData.hideHeaderFooter) {
            const [path, anchor] = textMapUrl.split('#');
            textMapUrl = `${path}?hideHeaderFooter=true${anchor ? '#' + anchor : ''}`;
        }
        if (eventData.type === EDocsEventType.TEXT_SELECTED || eventData.type === EDocsEventType.INSERT_CODE) {
            if (textMapUrl) {
                if (textMapUrl != undefined && textMapUrl.startsWith('http')) window.location.href = textMapUrl;
                else if (eventData.docsHostPort != undefined) window.location.href = eventData.docsHostPort + textMapUrl;
            }
        }
    }
}

let temp = new Main();

/**
 * The admin panel changed its theme while the docs are open in its frame : { type: 'THEME', theme: 'light' | 'dark' }.
 * The docs switch as the header toggle does (amPaletteFor is in theme_overrides/main.html). The header may be gone
 * (hideHeaderFooter), so the scheme is also set on the body directly.
 */
function applyPanelTheme(theme: string) {
    const palette = (<any>window).amPaletteFor?.(theme);
    if (!palette) return;
    for (const [key, value] of Object.entries(<{ [key: string]: string }>palette.color)) document.body.setAttribute(`data-md-color-${key}`, value);
    (<any>window).__md_set?.('__palette', palette);
    const input = <HTMLInputElement>document.getElementById(`__palette_${palette.index}`);
    if (input && !input.checked) {
        input.checked = true;
        input.dispatchEvent(new Event('change'));
    }
}

window.addEventListener('message', event => {
    const origin = event.origin;
    const eventData = event.data;
    if (!eventData || eventData.isAngularDevTools) return;
    if (eventData.type === 'THEME') return applyPanelTheme(eventData.theme);
    temp.processEventData(eventData);
});


// ==== Send back to parent ====
// The copy button of a code block : Material adds it when the block comes into view (content.lazy in mkdocs.yml), or
// when its tab is picked. One listener on the document hears the buttons of every block, whenever they came.
document.addEventListener('click', function (event) {
    const element = (<Element>event.target)?.closest?.('.md-clipboard');
    if (!element) return;
    let parentElement = element.parentElement;
    if (parentElement && parentElement.innerText && parentElement.innerText.trim()) {
        hidePlusIconInCode(parentElement, 'none');
        parent.postMessage(<IDocsEventData>{
            type: EDocsEventType.TEXT_COPIED,
            selectedText: parentElement.innerText.trim(),
        }, '*');
        hidePlusIconInCode(parentElement, 'initial');
    }
});

function hidePlusIconInCode(element: HTMLElement, display: 'none' | 'initial') {
    Array.from(<HTMLElement[]><any>document.getElementsByClassName("c1")).forEach((item) => {
        item.style.display = display;
    });
}

function hideContent() {
    document.getElementsByTagName('header')[0] && document.getElementsByTagName('header')[0].remove();
    document.getElementsByTagName('footer')[0] && document.getElementsByTagName('footer')[0].remove();
    const navs = <any>document.getElementsByTagName('nav');
    for (const nav of navs) {
        const navHtml: HTMLElement = nav;
        if (navHtml.classList.contains('md-tabs')) nav.remove();
    }
}

if (location.search.indexOf('hideHeaderFooter=true') >= 0) hideContent();
document.getElementsByTagName('body')[0].onload = () => {
    // document.getElementById('idOverlayDiv')[0].remove();
    if (location.search.indexOf('hideHeaderFooter=true') >= 0) hideContent();
};

// const div = document.createElement("div")
// div.setAttribute("id", "idOverlayDiv");
// document.getElementsByTagName('body')[0].appendChild(div);


// ==== Send back to parent end ====


// ==== Page tools : Copy as Markdown (the .md twin of the page, written by build/Build.ts) ====
// A page whose groups of tabs show the code in every language also has a twin per language, <page>.<language>.md :
// Copy, View Markdown and the links to ChatGPT and Claude take the twin of the language picked in the tabs, so an
// assistant reads the code of that language only, and they follow a change of tab.
const codeLanguageOfTab: { [tab: string]: string } = {
    'TypeScript': 'typescript', 'Python': 'python', 'PHP': 'php', 'C#': 'csharp',
    'Go': 'go', 'Rust': 'rust', 'Java': 'java', 'Kotlin': 'kotlin',
};

/** The language picked in the first group of tabs of the languages of the code : its tab and its slug, or nothing. */
function pickedCodeLanguage(): { tab: string; slug: string } | null {
    for (const set of Array.from(document.querySelectorAll('.tabbed-set'))) {
        const labels = Array.from(set.querySelectorAll(':scope > .tabbed-labels > label')) as HTMLLabelElement[];
        const tabOf = (label: HTMLLabelElement) => (label.textContent || '').trim();
        if (!labels.length || !labels.every(label => codeLanguageOfTab[tabOf(label)])) continue;
        const checked = labels.find(label => {
            const input = document.getElementById(label.htmlFor) as HTMLInputElement | null;
            return !!input && input.checked;
        }) || labels[0];
        return { tab: tabOf(checked), slug: codeLanguageOfTab[tabOf(checked)] };
    }
    return null;
}

function initPageTools() {
    const bar = <HTMLElement>document.querySelector('.am-page-tools');
    if (!bar) return;
    const pageMdUrl = bar.getAttribute('data-md-url') || '';
    const publicMdUrl = (bar.getAttribute('data-page-url') || '').replace(/\.html$/, '.md');
    const copyBtn = <HTMLButtonElement>bar.querySelector('[data-am-tool="copy"]');
    if (!copyBtn || !pageMdUrl) return;
    const inLanguage = (url: string, language: { slug: string } | null) => (language ? url.replace(/\.md$/, `.${language.slug}.md`) : url);
    let mdUrl = pageMdUrl;
    const barLabel = bar.querySelector('.am-page-tools__label');
    const follow = (clicked?: { tab: string; slug: string }) => {
        const language = clicked || pickedCodeLanguage();
        mdUrl = inLanguage(pageMdUrl, language);
        const ask = 'Read ' + inLanguage(publicMdUrl, language) + ' and help me use API Maker with it.';
        const chatgpt = <HTMLAnchorElement>bar.querySelector('[data-am-tool="chatgpt"]');
        if (chatgpt && publicMdUrl) chatgpt.href = 'https://chatgpt.com/?q=' + encodeURIComponent(ask);
        const claude = <HTMLAnchorElement>bar.querySelector('[data-am-tool="claude"]');
        if (claude && publicMdUrl) claude.href = 'https://claude.ai/new?q=' + encodeURIComponent(ask);
        if (barLabel) barLabel.textContent = language ? `This page in ${language.tab}` : 'This page';
    };
    follow();
    // Material picks the stored tab once the page is loaded : read the choice again then, and after every change. The
    // tab clicked says the language itself : Material moves the other groups to it after this event, maybe after us.
    setTimeout(() => follow(), 400);
    document.addEventListener('change', e => {
        const target = e.target as HTMLInputElement;
        if (!target || !target.matches || !target.matches('.tabbed-set > input')) return;
        const label = document.querySelector(`label[for="${target.id}"]`);
        const tab = label ? (label.textContent || '').trim() : '';
        follow(codeLanguageOfTab[tab] ? { tab, slug: codeLanguageOfTab[tab] } : undefined);
    });
    window.addEventListener('pageshow', () => follow());
    const label = copyBtn.lastChild;
    const originalText = label ? label.textContent : '';
    const done = (text: string, ok: boolean) => {
        if (label) label.textContent = text;
        if (ok) copyBtn.classList.add('is-done');
        setTimeout(() => {
            if (label) label.textContent = originalText;
            copyBtn.classList.remove('is-done');
        }, 2200);
    };
    // View Markdown is a button which opens the twin : a link to a .md file let Google find it, and Google counted each
    // twin as a page it does not index (Search Console, 10 Dec 2026).
    const view = bar.querySelector('[data-am-tool="view"]');
    if (view) view.addEventListener('click', () => window.open(mdUrl, '_blank', 'noopener'));
    copyBtn.addEventListener('click', async () => {
        try {
            const res = await fetch(mdUrl, { cache: 'no-cache' });
            if (!res.ok) throw new Error(String(res.status));
            const text = await res.text();
            await navigator.clipboard.writeText(text);
            done('Copied', true);
        } catch (e) {
            // No Markdown twin (local preview) or no clipboard : copy the plain text of the page instead.
            try {
                const article = <HTMLElement>document.querySelector('article.md-content__inner');
                const clone = <HTMLElement>article.cloneNode(true);
                Array.from(clone.querySelectorAll('.am-page-tools, .md-source-file, .md-content__button, nav, .headerlink')).forEach(el => el.remove());
                await navigator.clipboard.writeText(clone.innerText.trim());
                done('Copied as text', true);
            } catch (e2) {
                done('Not available', false);
            }
        }
    });
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initPageTools);
else initPageTools();
// ==== Page tools end ====


// ==== Sidebar cards : theme-overrides.css draws the card on the scroll box of each sidebar. Material sets that box's
// height inline (the room left in the window) ; it is copied to --am-sidebar-h, which the CSS uses as a max-height,
// so the card around a short list stays short. ====
function initSidebarHeights() {
    Array.from(document.querySelectorAll<HTMLElement>('.md-sidebar__scrollwrap')).forEach(wrap => {
        const sidebar = wrap.parentElement;
        if (!sidebar) return;
        const sync = () => {
            const height = wrap.style.height;
            if (sidebar.style.getPropertyValue('--am-sidebar-h') === height) return;
            if (height) sidebar.style.setProperty('--am-sidebar-h', height);
            else sidebar.style.removeProperty('--am-sidebar-h');
        };
        sync();
        new MutationObserver(sync).observe(wrap, { attributes: true, attributeFilter: ['style'] });
    });
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initSidebarHeights);
else initSidebarHeights();
// ==== Sidebar cards end ====


// ==== Side panels : Cmd/Ctrl + \ or the "Hide panels" button of the page tool bar hides the left nav and the table of
// contents, and shows them again. The choice is kept for the next pages : main.html sets the class again before the
// first paint. theme-overrides.css does the hiding, on wide screens only (below 60em both panels are in the drawer). ====
const panelsStorageKey = 'am.panels';
const panelsHiddenClass = 'am-panels-hidden';

function setPanelsHidden(hidden: boolean) {
    document.documentElement.classList.toggle(panelsHiddenClass, hidden);
    Array.from(document.querySelectorAll('[data-am-tool="panels"]')).forEach(btn => btn.setAttribute('aria-pressed', String(hidden)));
    try {
        if (hidden) localStorage.setItem(panelsStorageKey, 'hidden');
        else localStorage.removeItem(panelsStorageKey);
    } catch (e) {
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

document.addEventListener('keydown', (e: KeyboardEvent) => {
    if (!(e.metaKey || e.ctrlKey) || e.altKey || e.shiftKey) return;
    if (e.key !== '\\' && e.code !== 'Backslash') return;
    if (!window.matchMedia('(min-width: 60em)').matches) return;
    e.preventDefault();
    togglePanels();
});

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initPanelToggle);
else initPanelToggle();
// ==== Side panels end ====

// ==== Language of the code tabs ====
// Material (content.tabs.link) switches every group of tabs of the page to the label clicked, keeps the labels picked
// in localStorage (`<scope>.__tabs`, the last one first) and selects them when a page loads. Two cases it leaves :
// another browser tab of the docs which is open already, and a page shown again from the back-forward cache. Both
// follow the stored choice here. A group switched this way is marked `data-md-switching`, so Material moves it without
// storing the choice again (no storage event bouncing between browser tabs).
const tabsStorageSuffix = '.__tabs';

function followTabs(wanted: unknown) {
    if (!Array.isArray(wanted)) return;
    Array.from(document.querySelectorAll('.tabbed-set')).forEach(set => {
        const labels = Array.from(set.querySelectorAll(':scope > .tabbed-labels > label')) as HTMLLabelElement[];
        for (const name of wanted) {
            const label = labels.find(one => one.innerText.trim() === name);
            if (!label) continue;
            const input = document.getElementById(label.htmlFor) as HTMLInputElement | null;
            if (input && !input.checked) {
                label.setAttribute('data-md-switching', '');
                input.checked = true;
                input.dispatchEvent(new Event('change'));
            }
            return;
        }
    });
}

window.addEventListener('storage', (e: StorageEvent) => {
    if (!e.key || !e.key.endsWith(tabsStorageSuffix) || !e.newValue) return;
    try {
        followTabs(JSON.parse(e.newValue));
    } catch (error) {
        // Not a list of labels : nothing to follow.
    }
});

window.addEventListener('pageshow', (e: PageTransitionEvent) => {
    const read = (window as any).__md_get;
    if (!e.persisted || typeof read !== 'function') return;
    try {
        followTabs(read('__tabs'));
    } catch (error) {
        // Blocked storage : the page keeps the tabs it had.
    }
});
// ==== Language of the code tabs end ====


// ==== Table of contents, end of the page : Material selects the last heading which went above a line under the header.
// A heading close to the end of the page never gets there (the page can not scroll that far), so a click on its entry
// left an earlier one selected. Once the scroll of such a click has stopped, the clicked entry is selected here ; the
// next scroll gives the choice back to Material. ====
function initTocEndOfPage() {
    const toc = document.querySelector<HTMLElement>('.md-sidebar--secondary');
    if (!toc) return;
    const activeClass = 'md-nav__link--active';
    let giveBack: (() => void) | null = null;
    let waiting = 0;

    toc.addEventListener('click', e => {
        const link = (e.target as HTMLElement).closest<HTMLElement>('a.md-nav__link[href^="#"]');
        if (!link) return;
        if (giveBack) giveBack();
        window.clearInterval(waiting);
        let lastY = -1;
        let tries = 0;
        waiting = window.setInterval(() => {
            // The scroll may be smooth : wait until it stands still.
            if (window.scrollY !== lastY && ++tries < 30) { lastY = window.scrollY; return; }
            window.clearInterval(waiting);
            const atEnd = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
            if (!atEnd || link.classList.contains(activeClass)) return;
            const before = Array.from(toc.querySelectorAll('.' + activeClass));
            before.forEach(one => one.classList.remove(activeClass));
            link.classList.add(activeClass);
            const y = window.scrollY;
            const onScroll = () => { if (window.scrollY !== y && giveBack) giveBack(); };
            giveBack = () => {
                giveBack = null;
                window.removeEventListener('scroll', onScroll);
                link.classList.remove(activeClass);
                // Material writes the classes only when its answer changes : without a change, it is the one from before.
                if (!toc.querySelector('.' + activeClass)) before.forEach(one => one.classList.add(activeClass));
            };
            window.addEventListener('scroll', onScroll, { passive: true });
        }, 100);
    });
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initTocEndOfPage);
else initTocEndOfPage();
// ==== Table of contents, end of the page end ====

// ==== Tooltips (data-am-tip) start ====
// An element with data-am-tip shows its text in a bubble on hover and on keyboard focus ; data-am-tip-title, when
// given, is the bold first line. One bubble for the page, fixed to the viewport : the tables which scroll sideways
// do not clip it. Above the element, or below when there is no room.
let amTip: HTMLElement | null = null;
let amTipFor: HTMLElement | null = null;

function showAmTip(target: HTMLElement) {
    if (!amTip) {
        amTip = document.createElement('div');
        amTip.className = 'am-tip';
        amTip.setAttribute('role', 'tooltip');
        document.body.appendChild(amTip);
    }
    amTipFor = target;
    amTip.textContent = '';
    const title = target.getAttribute('data-am-tip-title');
    if (title) {
        const strong = document.createElement('strong');
        strong.textContent = title;
        amTip.appendChild(strong);
    }
    amTip.appendChild(document.createTextNode(target.getAttribute('data-am-tip') || ''));
    amTip.classList.remove('is-below');
    amTip.classList.add('is-on');
    const box = target.getBoundingClientRect();
    const tip = amTip.getBoundingClientRect();
    const gap = 8;
    const below = box.top - tip.height - gap < 4;
    const top = below ? box.bottom + gap : box.top - tip.height - gap;
    const left = Math.min(Math.max(4, box.left + box.width / 2 - tip.width / 2), window.innerWidth - tip.width - 4);
    amTip.classList.toggle('is-below', below);
    amTip.style.top = `${Math.round(top)}px`;
    amTip.style.left = `${Math.round(left)}px`;
    // the arrow points at the middle of the element, wherever the bubble was pushed to
    amTip.style.setProperty('--am-tip-arrow', `${Math.round(box.left + box.width / 2 - left)}px`);
}

function hideAmTip() {
    amTipFor = null;
    if (amTip) amTip.classList.remove('is-on');
}

const amTipTarget = (e: Event) => (e.target instanceof Element ? (e.target.closest('[data-am-tip]') as HTMLElement | null) : null);
document.addEventListener('mouseover', e => { const target = amTipTarget(e); if (target && target !== amTipFor) showAmTip(target); });
document.addEventListener('mouseout', e => {
    const target = amTipTarget(e);
    const into = e.relatedTarget instanceof Element ? e.relatedTarget.closest('[data-am-tip]') : null;
    if (target && target === amTipFor && into !== target && document.activeElement !== target) hideAmTip();
});
document.addEventListener('focusin', e => { const target = amTipTarget(e); if (target) showAmTip(target); });
document.addEventListener('focusout', e => { if (amTipTarget(e) === amTipFor) hideAmTip(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && amTipFor) hideAmTip(); });
window.addEventListener('scroll', () => { if (amTipFor) hideAmTip(); }, { passive: true, capture: true });
// ==== Tooltips (data-am-tip) end ====

// The raw output of the benchmark runs (autocannon, am_ws_load) starts folded : a button in its bar unfolds it
function initFoldedTerminals() {
    if (location.pathname.indexOf('/benchmarks/') < 0) return;
    document.querySelectorAll('.am-term').forEach((term: Element) => {
        const bar = term.querySelector('.am-term__bar');
        if (!bar || bar.querySelector('.am-term__toggle')) return;
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'am-term__toggle';
        const set = (folded: boolean) => {
            term.classList.toggle('am-term--folded', folded);
            button.textContent = folded ? 'Show the raw output' : 'Hide';
            button.setAttribute('aria-expanded', String(!folded));
        };
        button.addEventListener('click', () => set(!term.classList.contains('am-term--folded')));
        bar.appendChild(button);
        set(true);
    });
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initFoldedTerminals);
else initFoldedTerminals();

// Videos (build/am_videos.py) : the thumbnail is a button. A click puts the player of YouTube in its place, which starts at
// once : no request to YouTube before the click, so the page stays fast.
//
// What the visitor watched is kept in localStorage (no account, nothing sent anywhere) : for each video, where they stopped
// and whether they finished it. A video shows "Watched", or "Resume at 2:31" with a red line, and starts again from there.
// The website keeps the same thing under the same key (api_maker_website_rust/src/app/videos/video-progress.ts) ; each site
// has its own storage.
const VIDEO_ORIGIN = 'https://www.youtube-nocookie.com';
const VIDEO_PROGRESS_KEY = 'am-video-progress';

interface VideoProgress {
    t: number;          // where the visitor stopped, in seconds
    d: number;          // length of the video, in seconds
    done?: boolean;     // watched to its end
    at: number;         // when it was last watched (ms)
}

// A player on the page : what it says is written into the progress of its video
interface VideoWatch {
    slug: string;
    seconds: number;
    state: number;      // of YouTube : -1 not started, 0 ended, 1 playing, 2 paused, 3 buffering, 5 cued
    t: number;
    pending: VideoProgress | null;
    saved: number;
    hello: number;
}

const videoWatches = new Map<Window, VideoWatch>();

function readVideoProgress(): { [slug: string]: VideoProgress } {
    try {
        const saved = JSON.parse(localStorage.getItem(VIDEO_PROGRESS_KEY) || '{}');
        return saved && typeof saved === 'object' ? saved : {};
    } catch (e) {
        return {};
    }
}

// One video into the storage, read again first : another tab may have saved others meanwhile
function saveVideoProgress(slug: string, item: VideoProgress) {
    const all = readVideoProgress();
    all[slug] = item;
    try {
        localStorage.setItem(VIDEO_PROGRESS_KEY, JSON.stringify(all));
    } catch (e) {
        // No storage (private window, blocked) : nothing is kept
    }
}

// The last seconds of a video are its end screen : reaching them is finishing it
function videoEndsAt(seconds: number) {
    return seconds - Math.min(15, seconds * 0.1);
}

// Where a video starts again : where it was left, or 0 (never played, or finished)
function videoResumeAt(item: VideoProgress | undefined) {
    return item && !item.done && item.t >= 5 && item.t < item.d ? Math.floor(item.t) : 0;
}

function videoClock(seconds: number) {
    const s = Math.max(0, Math.round(seconds));
    const m = Math.floor(s / 60);
    const rest = String(s % 60).padStart(2, '0');
    return m >= 60 ? Math.floor(m / 60) + ':' + String(m % 60).padStart(2, '0') + ':' + rest : m + ':' + rest;
}

// The thumbnail of a video not playing says what was watched of it
function markVideo(figure: Element, all: { [slug: string]: VideoProgress }) {
    const slug = figure.getAttribute('data-am-slug');
    const button = figure.querySelector('.am-video__play');
    if (!slug || !button) return;
    button.querySelectorAll('.am-video__status, .am-video__bar').forEach(el => el.remove());
    const item = all[slug];
    const resume = videoResumeAt(item);
    const done = !!(item && item.done);
    figure.classList.toggle('am-video--watched', done);
    let extra = '';
    if (done || resume > 0) {
        const status = document.createElement('span');
        status.className = 'am-video__status';
        status.setAttribute('aria-hidden', 'true');
        status.textContent = done ? '✓ Watched' : 'Resume at ' + videoClock(resume);
        button.appendChild(status);
        extra = done ? 'watched' : 'resume at ' + videoClock(resume);
    }
    if (!done && resume > 0) {
        const bar = document.createElement('span');
        bar.className = 'am-video__bar';
        bar.setAttribute('aria-hidden', 'true');
        const fill = document.createElement('span');
        fill.style.width = Math.min(100, (item.t / item.d) * 100) + '%';
        bar.appendChild(fill);
        button.appendChild(bar);
    }
    // The button : "Watch · 1:48", or "Resume · 1:18 left". The length is kept aside the first time.
    const time = button.querySelector('.am-video__time');
    const watch = button.querySelector('.am-video__watch');
    if (time && !time.hasAttribute('data-am-length')) time.setAttribute('data-am-length', time.textContent || '');
    const length = time ? time.getAttribute('data-am-length') || '' : '';
    const resuming = !done && resume > 0;
    if (time) time.textContent = resuming ? videoClock(item.d - item.t) + ' left' : length;
    if (watch) watch.textContent = resuming ? 'Resume' : 'Watch';
    const title = figure.getAttribute('data-am-title') || 'Video';
    button.setAttribute('aria-label', 'Play the video: ' + title + (length ? ', ' + length : '') + (extra ? '. ' + extra : ''));
}

// A link of the text to the page of a video on the website gets the same mark : "✓ Watched" or "1:18 left"
function markVideoLinks(all: { [slug: string]: VideoProgress }) {
    document.querySelectorAll('.md-typeset a[href*="apimaker.dev/videos/"]').forEach(link => {
        if (link.closest('.am-video')) return;
        link.querySelectorAll('.am-video-mark').forEach(el => el.remove());
        const m = /apimaker\.dev\/videos\/([a-z0-9-]+)\/?(?:[?#]|$)/.exec(link.getAttribute('href') || '');
        const item = m ? all[m[1]] : undefined;
        if (!item) return;
        const resume = videoResumeAt(item);
        if (!item.done && !resume) return;
        const mark = document.createElement('span');
        mark.className = item.done ? 'am-video-mark am-video-mark--done' : 'am-video-mark';
        mark.textContent = item.done ? '✓ Watched' : videoClock(item.d - item.t) + ' left';
        link.appendChild(mark);
    });
}

function markVideos() {
    const all = readVideoProgress();
    document.querySelectorAll('.am-video[data-am-slug]').forEach(figure => markVideo(figure, all));
    markVideoLinks(all);
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', markVideos);
else markVideos();
// Another tab watched a video
window.addEventListener('storage', e => {
    if (e.key === VIDEO_PROGRESS_KEY || e.key === null) markVideos();
});

function playVideo(button: Element) {
    const figure = button.closest('.am-video');
    const id = figure && figure.getAttribute('data-am-video');
    if (!figure || !id) return;
    const slug = figure.getAttribute('data-am-slug') || '';
    const seconds = Number(figure.getAttribute('data-am-seconds')) || 0;
    const start = slug ? videoResumeAt(readVideoProgress()[slug]) : 0;
    const screen = document.createElement('div');
    screen.className = 'am-video__screen';
    const frame = document.createElement('iframe');
    frame.src = VIDEO_ORIGIN + '/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0&playsinline=1&enablejsapi=1'
        + '&origin=' + encodeURIComponent(location.origin) + (start ? '&start=' + start : '');
    frame.title = figure.getAttribute('data-am-title') || 'Video';
    frame.setAttribute('allow', 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share');
    frame.setAttribute('referrerpolicy', 'strict-origin-when-cross-origin');
    frame.setAttribute('allowfullscreen', '');
    if (slug && seconds > 0) trackVideo(frame, slug, seconds);
    screen.appendChild(frame);
    button.replaceWith(screen);
    figure.classList.add('am-video--playing');
    frame.focus();
}

// Once loaded, the player of YouTube is asked for its news, as its iframe API does ("listening"), again every 250 ms until
// it answers. It then sends where it is (infoDelivery, currentTime) while it plays, and its state (0 : ended).
function trackVideo(frame: HTMLIFrameElement, slug: string, seconds: number) {
    const watch: VideoWatch = { slug: slug, seconds: seconds, state: -1, t: -1, pending: null, saved: 0, hello: 0 };
    frame.addEventListener('load', () => {
        const win = frame.contentWindow;
        if (!win) return;
        videoWatches.set(win, watch);
        let tries = 0;
        const hello = () => {
            if (++tries > 40) window.clearInterval(watch.hello);
            win.postMessage(JSON.stringify({ event: 'listening', id: 1, channel: 'widget' }), VIDEO_ORIGIN);
        };
        hello();
        watch.hello = window.setInterval(hello, 250);
    });
}

function flushVideo(watch: VideoWatch) {
    if (!watch.pending) return;
    saveVideoProgress(watch.slug, watch.pending);
    watch.pending = null;
    watch.saved = Date.now();
}

// Where the player is : written every 5 s at most, at once when the video is finished
function recordVideo(watch: VideoWatch, seconds: number, ended: boolean) {
    const t = ended ? Math.floor(watch.seconds) : Math.min(Math.floor(seconds), Math.floor(watch.seconds));
    if (t === watch.t && !ended) return;
    watch.t = t;
    const before = readVideoProgress()[watch.slug];
    if (!before && t < 5 && !ended) return;
    const wasDone = !!(before && before.done);
    const done = ended || wasDone || t >= videoEndsAt(watch.seconds);
    watch.pending = done ? { t: t, d: watch.seconds, at: Date.now(), done: true } : { t: t, d: watch.seconds, at: Date.now() };
    if ((done && !wasDone) || Date.now() - watch.saved > 5000) flushVideo(watch);
}

window.addEventListener('message', e => {
    if (e.origin !== VIDEO_ORIGIN || !e.source) return;
    const watch = videoWatches.get(e.source as Window);
    if (!watch) return;
    let data: { event?: string; info?: any };
    try {
        data = typeof e.data === 'string' ? JSON.parse(e.data) : e.data;
    } catch (err) {
        return;
    }
    if (!data || typeof data !== 'object') return;
    // It answered : no more hellos. The state changes are asked for too, the end of the video comes with them.
    if (watch.hello) {
        window.clearInterval(watch.hello);
        watch.hello = 0;
        (e.source as Window).postMessage(JSON.stringify({ event: 'command', func: 'addEventListener', args: ['onStateChange'] }), VIDEO_ORIGIN);
    }
    const before = watch.state;
    const info = data.info;
    if (data.event === 'onStateChange' && typeof info === 'number') watch.state = info;
    if (data.event === 'infoDelivery' && info && typeof info === 'object') {
        if (typeof info.playerState === 'number') watch.state = info.playerState;
        // Playing or paused only : before it plays, a video started half-way still says 0
        if (typeof info.currentTime === 'number' && (watch.state === 1 || watch.state === 2)) recordVideo(watch, info.currentTime, false);
    }
    if (watch.state === 0 && before !== 0) recordVideo(watch, watch.seconds, true);
});

// The tab is closed or hidden : what is left is written now
function flushVideos() {
    videoWatches.forEach(watch => flushVideo(watch));
}
window.addEventListener('pagehide', flushVideos);
document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'hidden') flushVideos();
});

document.addEventListener('click', e => {
    const button = e.target instanceof Element ? e.target.closest('.am-video__play') : null;
    if (button) playVideo(button);
});

// A moving picture (docs/v4/common/screens/*-film.html) : its first picture waits, a click plays it in place, a second click
// stops it. Without this script, the link opens the moving picture.
document.addEventListener('click', e => {
    const film = e.target instanceof Element ? e.target.closest('.am-shot__frame--film') : null;
    const picture = film && film.querySelector('img');
    if (!film || !picture || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    const still = picture.getAttribute('data-still') || picture.getAttribute('src') || '';
    const plays = film.classList.toggle('am-shot__frame--plays');
    picture.setAttribute('data-still', still);
    picture.setAttribute('src', plays ? film.getAttribute('href') || still : still);
});


// ==== Search : Cmd + K on a Mac, Ctrl + K elsewhere, puts the cursor in the search field of the header and opens the
// search, as / and s do. Material's bundle may not be there yet (build/page_speed.py) : the search opens with its toggle
// (CSS), and Material, once started, finds it open. theme-overrides.css shows the key in the empty field. ====
function isEditable(target: EventTarget | null): boolean {
    const el = target as HTMLElement | null;
    return !!el && (el.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(el.tagName));
}

function openSearch() {
    const input = document.querySelector<HTMLInputElement>('.md-search__input');
    if (!input) return false;
    const toggle = document.getElementById('__search') as HTMLInputElement | null;
    if (toggle && !toggle.checked) {
        toggle.checked = true;
        toggle.dispatchEvent(new Event('change', { bubbles: true }));
    }
    // Before Material's bundle (window.document$ is one of its globals), build/page_speed.py gives the focus again once it runs
    if (!('document$' in window)) (window as any).amSearchOpened = true;
    input.focus();
    input.select();
    return true;
}

document.addEventListener('keydown', (e: KeyboardEvent) => {
    if (e.altKey || e.shiftKey || !(e.metaKey || e.ctrlKey)) return;
    if (e.code !== 'KeyK' && (e.key || '').toLowerCase() !== 'k') return;
    const mac = document.documentElement.classList.contains('am-mac');
    // Ctrl + K in a text field of a Mac deletes to the end of the line : it stays so
    if (mac && !e.metaKey && isEditable(e.target)) return;
    if (openSearch()) e.preventDefault();
}, true);
// ==== Search end ====


// ==== Filter of the left nav (theme_overrides/partials/am-nav-filter.html) : the left nav holds the pages of the open tab,
// and only the groups of the open page (navigation.prune). The filter reads every page of the nav from assets/nav.json
// (build/mkdocs_hooks.py, write_nav_json) the first time it is used. While it has words, the pages whose title (or group)
// has every one of them take the place of the tree : those of this tab first, then those of the other tabs. ====
interface INavJson {
    tabs: string[];
    pages: [number, string, string, string][];  // tab index, title, url from the root of the site, "Group › Sub-group"
}

interface INavHit {
    tab: number;
    title: string;
    url: string;
    trail: string;
    rank: number;
    order: number;
}

const NAV_OTHER_TABS_MAX = 25;
let navJson: Promise<INavJson | null> | null = null;

function loadNavJson(src: string): Promise<INavJson | null> {
    if (!navJson) {
        navJson = fetch(src, { credentials: 'same-origin' })
            .then(response => (response.ok ? response.json() : null))
            .catch(() => null)
            .then(data => {
                if (!data) navJson = null; // tried again at the next word
                return data;
            });
    }
    return navJson;
}

function navWords(text: string): string[] {
    return text.toLowerCase().split(/\s+/).filter(Boolean);
}

// 0 : the title starts with what was typed, 1 : has it, 2 : has every word, 3 : the words are in its groups too
function navRank(title: string, trail: string, query: string, words: string[]): number {
    const lower = title.toLowerCase();
    if (lower.startsWith(query)) return 0;
    if (lower.indexOf(query) >= 0) return 1;
    if (words.every(word => lower.indexOf(word) >= 0)) return 2;
    const all = lower + ' ' + trail.toLowerCase();
    return words.every(word => all.indexOf(word) >= 0) ? 3 : -1;
}

// The text, with each word that was typed in a <mark>
function markWords(parent: HTMLElement, text: string, words: string[]) {
    const lower = text.toLowerCase();
    const marked: boolean[] = new Array(text.length).fill(false);
    for (const word of words) {
        let at = lower.indexOf(word);
        while (at >= 0) {
            for (let i = at; i < at + word.length; i++) marked[i] = true;
            at = lower.indexOf(word, at + word.length);
        }
    }
    let i = 0;
    while (i < text.length) {
        let j = i;
        while (j < text.length && marked[j] === marked[i]) j++;
        const part = text.slice(i, j);
        if (marked[i]) {
            const mark = document.createElement('mark');
            mark.textContent = part;
            parent.appendChild(mark);
        } else {
            parent.appendChild(document.createTextNode(part));
        }
        i = j;
    }
}

function initNavFilter(box: HTMLElement) {
    const input = box.querySelector<HTMLInputElement>('.am-nav-filter__input');
    const clear = box.querySelector<HTMLButtonElement>('.am-nav-filter__clear');
    const results = box.nextElementSibling as HTMLElement | null;
    const nav = box.parentElement;
    const src = box.getAttribute('data-am-nav-src');
    if (!input || !clear || !results || !results.classList.contains('am-nav-filter__results') || !nav || !src) return;
    const tabTitle = box.getAttribute('data-am-tab') || '';
    const root = new URL('..', new URL(src, location.href)); // nav.json is in assets/
    const here = location.pathname.replace(/\/index\.html$/, '/');
    let active = -1;

    const hrefOf = (url: string) => {
        const target = new URL(url === 'index.html' ? '' : url, root);
        return target.origin === location.origin ? target.pathname + target.search + target.hash : target.href;
    };
    const hits = () => Array.from(results.querySelectorAll<HTMLAnchorElement>('.am-nav-filter__hit'));
    const setActive = (index: number) => {
        const all = hits();
        if (!all.length) { active = -1; return; }
        active = (index + all.length) % all.length;
        all.forEach((hit, i) => hit.classList.toggle('is-active', i === active));
        all[active].scrollIntoView({ block: 'nearest' });
    };
    const heading = (text: string) => {
        const title = document.createElement('div');
        title.className = 'am-nav-filter__heading';
        title.textContent = text;
        results.appendChild(title);
    };
    const hitOf = (hit: INavHit, words: string[], tabs: string[], showTab: boolean) => {
        const link = document.createElement('a');
        link.className = 'am-nav-filter__hit';
        link.href = hrefOf(hit.url);
        if (link.pathname.replace(/\/index\.html$/, '/') === here && link.origin === location.origin) link.setAttribute('aria-current', 'page');
        const title = document.createElement('span');
        title.className = 'am-nav-filter__title';
        markWords(title, hit.title, words);
        link.appendChild(title);
        const trail = [showTab ? tabs[hit.tab] : '', hit.trail].filter(Boolean).join(' › ');
        if (trail) {
            const where = document.createElement('span');
            where.className = 'am-nav-filter__trail';
            markWords(where, trail, words);
            link.appendChild(where);
        }
        results.appendChild(link);
    };

    const render = (data: INavJson | null, query: string) => {
        if (input.value.trim().toLowerCase() !== query) return; // a newer word came meanwhile
        results.textContent = '';
        active = -1;
        if (!data) {
            heading('The list of pages could not be read. Try again.');
            return;
        }
        const words = navWords(query);
        const tab = data.tabs.indexOf(tabTitle);
        const found: INavHit[] = [];
        data.pages.forEach((page, order) => {
            const rank = navRank(page[1], page[3], query, words);
            if (rank >= 0) found.push({ tab: page[0], title: page[1], url: page[2], trail: page[3], rank: rank, order: order });
        });
        found.sort((a, b) => a.rank - b.rank || a.order - b.order);
        const mine = found.filter(hit => hit.tab === tab);
        const others = found.filter(hit => hit.tab !== tab).slice(0, NAV_OTHER_TABS_MAX);
        if (!mine.length && !others.length) {
            heading('No page matches « ' + input.value.trim() + ' ».');
            return;
        }
        if (!mine.length) heading('Nothing in ' + tabTitle + '.');
        mine.forEach(hit => hitOf(hit, words, data.tabs, false));
        if (others.length) {
            heading('In other tabs');
            others.forEach(hit => hitOf(hit, words, data.tabs, true));
        }
        setActive(0);
    };

    const update = () => {
        const query = input.value.trim().toLowerCase();
        const filtering = query.length > 0;
        clear.hidden = !input.value;
        nav.classList.toggle('am-nav--filtering', filtering);
        results.hidden = !filtering;
        if (!filtering) {
            results.textContent = '';
            active = -1;
            return;
        }
        // The results start at the top of the card
        const wrap = box.closest('.md-sidebar__scrollwrap');
        if (wrap) wrap.scrollTop = 0;
        loadNavJson(src).then(data => render(data, query));
    };

    // The list of pages comes as soon as the reader goes to the field, so the first word finds it there
    const preload = () => { loadNavJson(src); };
    input.addEventListener('focus', preload, { once: true });
    input.addEventListener('pointerenter', preload, { once: true });
    input.addEventListener('input', update);
    clear.addEventListener('click', () => {
        input.value = '';
        update();
        input.focus();
    });
    input.addEventListener('keydown', (e: KeyboardEvent) => {
        if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
            if (results.hidden) return;
            e.preventDefault();
            setActive(active + (e.key === 'ArrowDown' ? 1 : -1));
        } else if (e.key === 'Enter') {
            const hit = hits()[active < 0 ? 0 : active];
            if (!hit) return;
            e.preventDefault();
            hit.click();
        } else if (e.key === 'Escape') {
            e.preventDefault();
            e.stopPropagation();
            if (input.value) {
                input.value = '';
                update();
            } else {
                input.blur();
            }
        }
    });
    // The page shown again by the back button keeps what was typed : the list follows it
    if (input.value) update();
}

function initNavFilters() {
    Array.from(document.querySelectorAll<HTMLElement>('.am-nav-filter')).forEach(initNavFilter);
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initNavFilters);
else initNavFilters();
// ==== Filter of the left nav end ====
