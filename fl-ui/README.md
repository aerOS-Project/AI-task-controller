# aerOS Federated Learning Portal
Frontend of the aerOS Federated Learning Portal developed using Vue.js

aerOS Meta-OS users land to the welcome page after performing the logging process interacting with Oauth2.0 protocol of Keycloak Identity Manager (IdM). This introductory page consists of a central descriptive part and the side navigation menu.On the navigation menu you can find the logout button, settings button to choose the language user needs and the name of the user. When it comes to the navigation menu, the user can choose from several options, the current list follows below:

* Home (__~/components/HomeComponent.vue__): by clicking this item the user will be redirect to the home page of the Portal.

* Training (__~/views/TrainingView.vue__): Clicking on this option, will redirect to the training algorithm view. Here you will find the algorithms list  could be trained to get the correct model. Before training, it's necessary set the correct configuration ( available clients, encryptio etc) using the modal that it's openned clicking on the pen-book icon. Once save it, the training could be started using the botton "Train Algorithm".

Beside the configuration pop up, can find a eye icon when it is clicked, open a pop up showing the configuration setted or the last configuration saved.

Below of the algorithm list, there is a log list that show in real time the status of the application ( Training round, epochs, websocket connected/disconnected etc). Finally, if it's needed clean the logs, next to the train button, can find a "Clean Logs" button.

* Models (__~/views/ModelsView.vue__): By clicking in the Models view, user will be redirect to the Models View when show a list of the models has been trained. This Model list is a dropdown list and the user could see all the models trained in the differents rows of the dropdown. Beside, in this rows the user could find differents metrics about the training like Rounds or Evaluation Metrics. Finally, all the models trained have a download button where the user could download the pickel file for this model.

## Project setup
```
yarn install
```

### Compiles and hot-reloads for development
```
yarn serve
```

### Compiles and minifies for production
```
yarn build
```

### Lints and fixes files
```
yarn lint
```

### Customize configuration
See [Configuration Reference](https://cli.vuejs.org/config/).

## Keycloak configuration

The included [keycloak.json](public/keycloak.json) file has been configured to be used in development mode, because the *dashboard* Keycloak Client has a configured redirect URL of *http://localhost:8081*. For production, please use the proper configuration according to your continuum.
