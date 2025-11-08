# VM Lab

Bu proje, sanal makineler ve otomatik yapılandırma süreçlerini test etmek için hazırlanmış bir laboratuvar ortamıdır.

## Klasör Yapısı

vm-lab/
│
├── Vagrantfile        # Sanal makinelerin yapılandırması
├── bootstrap.sh       # VM ilk kurulum (bootstrap) script'i
├── agent/             # Agent ile ilgili dosyalar
├── api/               # API servislerinin kaynak kodları
├── deploy/            # Deployment (dağıtım) betikleri
└── scripts/           # Yardımcı scriptler

## Kullanım

### 1. Ortamı başlat
vagrant up

### 2. Sanal makineye bağlan
vagrant ssh

### 3. Bootstrap script’ini çalıştır
bash bootstrap.sh

## Gereksinimler

- Vagrant
- VirtualBox veya desteklenen bir provider
- Bash / Git

## Katkı
Projeyi fork’layarak geliştirme yapabilir, pull request açabilirsin.

---

Yazar: Kaan
Amaç: Sanal ortamda otomatik kurulum, servis testi ve DevOps deneyleri için laboratuvar projesi.
