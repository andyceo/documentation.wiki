<?php

// Скрипт генерации файлов настроек для Apache

$vhost_ip = '127.0.0.1'; //nginx + apache configuration
$vhost_port = '80';
$admin_email = 'andyceo@yandex.ru';
$drupal6_dir = '/var/www/drupal6';
$apache_log_dir = '/var/log/apache2';

$hosts_file = 'drupal6_sites.txt';
$apache_dir = '/etc/apache2/sites-available';
$in_one_file = 'drupal6'; //generate 1 file if filename is set, or several files if empty string

$template = <<<VirtualHost
<VirtualHost $vhost_ip:$vhost_port>
    ServerAdmin $admin_email
    ServerName #ServerName#
    ServerAlias www.#ServerName#
    #ServerAlias#

    DocumentRoot $drupal6_dir

    ErrorLog $apache_log_dir/#ServerName#_error.log
    LogLevel warn
    CustomLog $apache_log_dir/#ServerName#_access.log combined

</VirtualHost>
VirtualHost;

$hosts = file_get_contents($hosts_file);
$hosts = explode("\n", $hosts);
$hosts = array_map('trim', $hosts);

$file = '';
foreach ($hosts as $host) {
  $_hosts = explode(',', $host);
  $_hosts = array_map('trim', $_hosts);
  $host = array_shift($_hosts);

  $server_alias = '';
  foreach ($_hosts as $alias) {
    $server_alias .= "\n    ServerAlias $alias\n";
    $server_alias .= "    ServerAlias www.$alias\n";
  }

  $vhost = str_replace('#ServerName#', $host, $template);
  $vhost = str_replace('#ServerAlias#', $server_alias, $vhost);
  $file .= $vhost;

  if (!$in_one_file) {
    $fp = fopen ($apache_dir . '/' . $host, "w+");
    fwrite($fp, $file);
    fclose($fp);
    $file = '';
  }
  else {
    $file .= " \n\n\n";
  }

}

if ($in_one_file) {
  $fp = fopen ($apache_dir . '/' . $in_one_file, "w+");
  fwrite($fp, $file);
  fclose($fp);
}

echo 'All ok!';
