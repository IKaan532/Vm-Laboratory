# VM Lab

This project is designed as a laboratory environment for testing virtual machines and automated configuration processes.

## Folder Structure

vm-lab/
│
├── Vagrantfile        # Configuration for virtual machines
├── bootstrap.sh       # VM initial setup (bootstrap) script
├── agent/             # Files related to the agent
├── api/               # API service source code
├── deploy/            # Deployment scripts
└── scripts/           # Utility scripts

## Usage

### 1. Start the environment
vagrant up

### 2. Connect to the virtual machine
vagrant ssh

### 3. Run the bootstrap script
bash bootstrap.sh

## Requirements

- Vagrant
- VirtualBox or any supported provider
- Bash / Git

## Contribution
You can fork the project, make improvements, and open pull requests.

---

**Author:** Kaan  Üstüntaş
**Purpose:** A lab project for automated setup, service testing, and DevOps experimentation.

---

# Türkçe Açıklama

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

**Yazar:** Kaan  Üstüntaş
**Amaç:** Sanal ortamda otomatik kurulum, servis testi ve DevOps deneyleri için laboratuvar projesi.
