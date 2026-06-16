tinyproxy
=========


sudo apt install tinyproxy
# ,,,edit config...
sudo systemctl restart tinyproxy
curl -v --proxy http://<your_proxy_ip>:<port> http://google.com
