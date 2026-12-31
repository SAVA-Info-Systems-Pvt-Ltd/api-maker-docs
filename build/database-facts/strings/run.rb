# Opens every connection string of cases.json for Ruby : ruby run.rb <cases.json> <out.json>
require 'json'

def open_one(c, text, probe)
  if c['driver'] == 'pg'
    require 'pg'
    db = PG.connect(text)
    found = { version: PG::VERSION, encrypted: db.exec('SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()').getvalue(0, 0) == 't' }
    begin
      db.exec('INSERT INTO am_items (id) VALUES (1)') if probe
    rescue PG::Error => e
      found[:error] = { 'result.error_field(PG::Result::PG_DIAG_SQLSTATE)' => e.result.error_field(PG::Result::PG_DIAG_SQLSTATE) }
    end
    db.close
  else
    require 'active_record'
    ActiveRecord::Base.establish_connection(text)
    db = ActiveRecord::Base.connection
    found = { version: ActiveRecord.version.to_s, encrypted: db.select_rows("SHOW SESSION STATUS LIKE 'Ssl_cipher'")[0][1] != '' }
    begin
      db.execute('INSERT INTO am_items (id) VALUES (1)') if probe
    rescue ActiveRecord::StatementInvalid => e
      found[:error] = { 'cause.error_code' => e.cause.error_code }
    end
    ActiveRecord::Base.remove_connection
  end
  found
end

rows = JSON.parse(File.read(ARGV[0])).select { |c| c['runner'] == 'ruby' }.map do |c|
  row = { id: c['id'] }
  begin
    row.merge!(open_one(c, c['string'], true), ok: true)
  rescue StandardError, LoadError => e
    row.merge!(ok: false, says: e.message[0, 200])
  end
  unless c['tls'].empty?
    begin
      row[:tls] = open_one(c, c['tls'], false)[:encrypted]
    rescue StandardError => e
      row[:tls_says] = e.message[0, 200]
    end
  end
  row
end
File.write(ARGV[1], JSON.generate(rows))
