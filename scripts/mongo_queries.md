### Tüm makineler
db.machines.find({}, {hostname:1, tags:1, ips:1})

### Son 5 metrik kaydı
db.metrics.find().sort({ts:-1}).limit(5)

### Disk %80 üstü olan makineler
db.metrics.aggregate([
  {$sort:{ts:-1}},
  {$group:{_id:"$vmId", last:{$first:"$$ROOT"}}},
  {$match:{"last.disk.root_used_pct":{$gte:80}}},
  {$project:{vmId:1,"last.disk.root_used_pct":1,"last.ts":1}}
])

### Son 10 dakikadır offline olan makineler
var cutoff = new Date(Date.now() - 10*60*1000)
db.machines.find({lastSeen:{$lt:cutoff}}, {hostname:1,lastSeen:1})

