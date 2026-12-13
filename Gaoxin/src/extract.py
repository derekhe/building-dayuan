import osmium,json,collections
f=[]
p=osmium.FileProcessor('work/sichuan.osm.pbf').with_locations().with_filter(osmium.filter.KeyFilter('building','building:part','highway','natural','waterway','landuse','leisure','name','railway','boundary'))
print(p.header.get('osmosis_replication_timestamp'))
for e in p:
 if not e.is_way() and not e.is_node():continue
 n=e if e.is_node() else e.nodes[0]
 if not n.location.valid() or not ((103.965<n.lon<104.11 and 30.484<n.lat<30.625) or (103.89<n.lon<104.01 and 30.695<n.lat<30.82)):continue
 f.append([e.id,dict(e.tags),[[n.lon,n.lat]] if e.is_node() else [[q.lon,q.lat] for q in e.nodes]])
print(len(f),collections.Counter(k for i,d,p in f for k in d if 'building' in k or 'height' in k))
json.dump(f,open('Gaoxin/work/osm.json','w',encoding='utf8'),ensure_ascii=False)
