## Отобразить Views программно

    // get the view machine id
    $view = \Drupal\views\Views::getView('view_machine_id');
     
    // set the display machine id
    $view->setDisplay('view_display_machine_id');
     
    // set arguments/filter values
    $view->setArguments(array('filter_value_1', 'filter_value_2'));
     
    $variables['theview'] = $view->render();
    
И потом в twig-шаблоне:

    {{ theview }}

Ссылки: 

- [Drupal 8 : View : Programmatic : Render with Arguments](http://gccgeek.com/content/drupal-8-view-programmatic-render-arguments)
