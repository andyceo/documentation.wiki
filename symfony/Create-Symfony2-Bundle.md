## Main instructions

- The first assumption is that you already have a repository with bundle in it.
- If so, install Symfony (or maybe you already have Symfony installed).
- Update `composer.json` file. Create a section `repositories`, usually it placed between `require` and `scripts` sections and place the LanderBundle repository to the section `repositories`:
  
          "repositories": [
              {
                  "type": "package",
                  "package": {
                      "name": "vendor/your-bundle",
                      "version": "master",
                      "autoload": { "psr-0": { "Vendor\\YourBundle": "" } },
                      "target-dir": "Vendor/YourBundle",
                      "source": {
                          "url": "git@bitbucket.org:vendor/yourbundle.git",
                          "type": "git",
                          "reference": "master"
                      }
                  }
              }
          ],

- In the `require` section of `composer.json`, put the LanderBundle with version:
  
          "require": {
              "vendor/your-bundle": "dev-master"
          },
  
- Run `composer update` in Symfony directory.
  
- Enable the LanderBundle.
  
          // app/AppKernel.php
  
          // ...
          class AppKernel extends Kernel
          {
              // ...
  
              public function registerBundles()
              {
                  $bundles = array(
                      // ...,
                      new Vendor\YourBundle\VendorYourBundle(),
                  );
  
                  // ...
              }
          }
  
- Configure the YourBundle if needed (`app/config/config.yml`).
  
- Include routing from YourBundle to the installed Symfony2 project. In file `app/config/routing.yml`, add following:
  
          vendor_your_bundle:
              resource: "@VendorYourBundle/Resources/config/routing.yml"
  
- Install resources:
  
          app/console assets:install

## Дополнительные инструкции

- Хорошая инструкция по созданию и опубликованию своего бандла: [Writing and Publishing Your First Symfony2 Bundle](http://blog.newbridgegreen.com/writing-and-publishing-your-first-symfony2-bundle/) или [китайский вариант](http://www.tuicool.com/articles/VfuA7f)
- Мы не будем регистрировать наш бандл на https://packagist.org/, как это делают открытые бандлы (см., например, [RpcBundle.php](https://packagist.org/packages/seven/symfony-rpc-bundle) от Sergey Kolodyazhnyy), поэтому надо указать репозиторий в composer.json файле. [How to use Composer without Packagist like a Newbie](http://www.craftitonline.com/2012/03/how-to-use-composer-without-packagist-like-a-newbie/) Пример для бандла YourBundle:

                "repositories": [
                    {
                        "type": "package",
                        "package": {
                            "name": "vendor/your-bundle",
                            "version": "master",
                            "autoload": { "psr-0": { "Vendor\\YourBundle": "" } },
                            "target-dir": "Vendor/YourBundle",
                            "source": {
                                "url": "git@bitbucket.org:vendor/yourbundle.git",
                                "type": "git",
                                "reference": "master"
                            }
                        }
                    }
                ],

- Еще 3 интересные ссылки: [Symfony 2: Bundles](http://trish.in/symfony-2-bundles) (рекомендую!), [Symfony 2: Полезные библиотеки и бандлы](http://habrahabr.ru/post/142541/) и [Symfony Components](http://habrahabr.ru/post/142541/)
