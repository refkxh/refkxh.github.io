from fp.fp import FreeProxy
from scholarly import scholarly, ProxyGenerator, _proxy_generator
import jsonpickle
import json
from datetime import datetime
import os


class ScholarProxyList(FreeProxy):
    # The site moved HTTPS into Protocol and dropped Code (free-proxy #66).
    _REQUIRED_COLUMNS = ('ip:port', 'protocol')

    def _criteria(self, row):
        return row['protocol'].lower() in ('http', 'https')

    def get_proxy_list(self, repeat=False):
        # Scholarly omits repeat when refreshing and assumes a nonempty list.
        proxies = super().get_proxy_list(repeat)
        if not proxies:
            raise RuntimeError("Proxy list contains no HTTP or HTTPS candidates")
        return proxies


# Scholarly constructs its own FreeProxy for each rotating proxy session.
_proxy_generator.FreeProxy = ScholarProxyList
pg = ProxyGenerator()
if not pg.FreeProxies():
    raise RuntimeError("No working proxy available for Google Scholar")
scholarly.use_proxy(pg)


author: dict = scholarly.search_author_id(os.environ['GOOGLE_SCHOLAR_ID'])
scholarly.fill(author, sections=['basics', 'indices', 'counts', 'publications'])
name = author['name']
author['updated'] = str(datetime.now())
author['publications'] = {v['author_pub_id']:v for v in author['publications']}
print(json.dumps(author, indent=2))
os.makedirs('results', exist_ok=True)
with open(f'results/gs_data.json', 'w') as outfile:
    json.dump(author, outfile, ensure_ascii=False)

shieldio_data = {
  "schemaVersion": 1,
  "label": "citations",
  "message": f"{author['citedby']}",
}
with open(f'results/gs_data_shieldsio.json', 'w') as outfile:
    json.dump(shieldio_data, outfile, ensure_ascii=False)
