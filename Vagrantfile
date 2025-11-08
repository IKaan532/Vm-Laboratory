Vagrant.configure("2") do |config|
  config.vm.box = "ubuntu/jammy64"

  api_url   = "http://192.168.56.1:8080"
  api_token = "change-me"

  vms = [
    {name: "vm1", ip: "192.168.56.11", mem: 1024, cpu: 1, tags: "prod,web"},
    {name: "vm2", ip: "192.168.56.12", mem: 1024, cpu: 1, tags: "prod,api"},
    {name: "vm3", ip: "192.168.56.13", mem: 1024, cpu: 1, tags: "prod,db"},
    {name: "vm4", ip: "192.168.56.14", mem: 1024, cpu: 1, tags: "staging,web"},
    {name: "vm5", ip: "192.168.56.15", mem: 1024, cpu: 1, tags: "staging,api"}
  ]

  vms.each do |v|
    config.vm.define v[:name] do |node|
      node.vm.hostname = v[:name]

      node.vm.network "private_network", ip: v[:ip], virtualbox__hostonlyadapter: 1



      node.vm.provider "virtualbox" do |vb|
        vb.memory = v[:mem]
        vb.cpus   = v[:cpu]
      end

      node.vm.provision "shell", path: "bootstrap.sh",
        args: [api_url, api_token, v[:tags]]
    end
  end
end
