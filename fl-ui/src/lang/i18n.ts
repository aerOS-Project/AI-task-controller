import { createI18n } from 'vue-i18n'

const messages = {
    en:{
        socket: {
            saveConfigError: 'Error saving configuration',
            saveConfigSuccess: 'Configuration saved successfully',
            trainModelError: 'Error training model',
            trainModelSuccess: 'Model trained successfully',
            trainModelStarted: 'Training started',
            connected: 'Websocket Connected',
            disconnected: 'Websocket Disconnected',
            error: 'Websocket Error',
            
        },
        route: {
            home: 'Home',
            training: 'Algorithm Training',
            models: 'Available Models'
        },
        navbar: {
            dashboard: 'Dashboard',
            github: 'Github',
            logOut: 'Log Out',
            profile: 'Profile',
            theme: 'Theme',
            size: 'Global Size'
        },
        login: {
            title: 'aerOS',
            logIn: 'Login',
            username: 'Username',
            password: 'Password',
            any: 'any',
            thirdparty: 'Or connect with',
            thirdpartyTips: 'Can not be simulated on local, so please combine you own business simulation! ! !'
        },
        permission: {
            addRole: 'New Role',
            editPermission: 'Edit',
            roles: 'Your roles',
            switchRoles: 'Switch roles',
            tips: 'In some cases, using v-permission will have no effect. For example: Element-UI  el-tab or el-table-column and other scenes that dynamically render dom. You can only do this with v-if.',
            delete: 'Delete',
            confirm: 'Confirm',
            cancel: 'Cancel'
        },
        errorLog: {
            tips: 'Please click the bug icon in the upper right corner',
            description: 'Now the management system are basically the form of the spa, it enhances the user experience, but it also increases the possibility of page problems, a small negligence may lead to the entire page deadlock. Fortunately Vue provides a way to catch handling exceptions, where you can handle errors or report exceptions.',
            documentation: 'Document introduction'
        },
        tagsView: {
            refresh: 'Refresh',
            close: 'Close',
            closeOthers: 'Close Others',
            closeAll: 'Close All'
        },
        settings: {
            settings: 'Settings',
            english: 'English',
            spanish: 'Spanish',
            title: 'Page style setting',
            theme: 'Theme Color',
            tagsView: 'Open Tags-View',
            fixedHeader: 'Fixed Header',
            sidebarLogo: 'Sidebar Logo'
        },
        'common': {
            start: 'Start',
            'required': 'required',
            'close': 'Close',
            'delete': 'Delete',
            'accept': 'Accept',
            'cancel': 'Cancel',
            'success': 'Success',
            'error': 'Error',
            'warning': 'Warning',
            closeDialog: 'Are you sure to close this dialog?',
            ok: 'Ok'
        },
        'models': {
            'search': 'Search'
        },
        overview: {
            configurationTitle: 'Configuration',
            details: 'Details',
            showPopupConfigNameColumn: 'Configuration Name',
            showPopupValueColumn: 'Value',
            logTitle: 'Logs Information',
            tableColumnModelName: 'Algorithm Name',
            tableColumnModelVersion: 'Algorithm version',
            encryption_name: 'Encryption',
            models: 'Algorithms',
            tableColumnActions: 'Actions',
            viewModel: 'View Configuration',
            TrainModel: 'Train Algorithm',
            clearLogs: 'Clear Logs',
            headerTrainView: 'Train Algorithm',
            trainModelDialogTitle: 'Train Algorithm: ',
            trainModelDialogQuestion: 'Are you sure you want to train this Algorithm?',
            editModel: 'Edit Configuration',
            editModelDialogTitle: 'Edit Algorithm',
            number_of_rounds: 'Number of rounds:',
            min_fit_clients: 'Min fit clients:',
            min_available_clients: 'Min available clients:',
            eval_metrics: 'Evaluation metrics:',
            eval_metrics_value: 'Value evaluation metrics:',
            type_of_strategy: 'Type of Strategy',
            encryption: 'Encryption Type',
            configurationStored: 'Configuration stored',
            fieldsRequired: 'All fields are required',
            ecryptionFieldsRequired: 'Dp-Adaptive fields are required',
            FLTrainingstarted: 'FL Training has started',
            classification_base2_description: 'Machine Learning models for binary classification problems predict a binary outcome (one of two possible classes).',
            classification_base_description: 'Machine Learning models for classification problems predict a categorical outcome (one of several possible classes).',
            regression_base_description: 'Machine Learning models for regression problems predict a numeric value.',
            F1: 'F1',
            F1_metric_name: 'Stopping Flag',
            F1_metric_value: 'Stopping Target',
            round: 'Round',
            successfully: ' has successfully finished',
            finished: 'The FL training has been finished',
            findModel: 'you can find',
            modelText: 'model',
            hereDownload: 'here',
            trainStart: 'Training has started',
            errorTrain: 'Error in the training process',
            stopEnoughLo: 'The FL training has been stopped because not enough available local operations.',
            stopMetricTarget: 'Evaluation metric requirement achieved.',
            epoch: 'Epoch',
            searchBar: 'Search by algorithm name',
        },
        encryption_table: {
            num_sampled_clients: 'Number sampled clients',
            init_clip_norm: 'Init clip norm',
            noise_multiplier: 'Noise multiplier',
            server_side_noising: 'Server side noising',
            clip_count_stddev: 'Standard clip count',
            clip_norm_target_quantile: 'Clip norm target quantile',
            clip_norm_lr: 'Clip norm lr'
        
        },
        availableModel: {
            tableColumnModelName: 'Model Name',
            tableColumnModelDescription: 'Description Model',
            tableInformationColumnModelDownload: 'Download Model',
            tableInformationColumnModelDate: 'Date',
            tableInformationColumnModelDatasetSize: 'Dataset Size',
            tableInformationColumnModelFlLocalOperations: 'FL Local Operations',
            tableInformationColumnModelFlTrainingRounds: 'FL Training Rounds',
            tableInformationColumnModelMse: 'F1',
            searchBar: 'Search by model name',
            tittle: 'Available Models',
            models: 'Models',
            buttonDownload: 'Download',
            notAvailable: 'Not Available',
            eval_metrics: 'Evaluation metrics',
            exampleDescription: 'Example Description'
        },
        home: {
            title: 'Welcome to the aerOS Federated Learning Portal',
            newTraining: 'Start new training',
            viewAvailableModels: 'View available models',
            description: 'This is the Federated Learning Portal for aerOS. Here you can view the status of your training algorithms, view logs, and train new algorithms.'
        },
        shell: {
            header: 'Training Information',
            subHeader: 'Here you can see the information of model training'
        }
    },
    es:{
        socket:{
            saveConfigError: 'Error al guardar la configuración',
            saveConfigSuccess: 'Configuración guardada con éxito',
            trainModelError: 'Error al entrenar el modelo',
            trainModelSuccess: 'Modelo entrenado con éxito',
            trainModelStarted: 'Entrenamiento iniciado'
        },
        'route': {
            'home': 'Inicio',
            'training': 'Nuevo Entrenamiento',
            'models': 'Modelos disponibles'

        },
        'navbar': {
            'dashboard': 'Tablero',
            'github': 'Github',
            'logOut': 'Cerrar sesión',
            'profile': 'Perfil',
            'theme': 'Tema',
            'size': 'Tamaño global'
        },
        'login': {
            'title': 'aerOS',
            'logIn': 'Iniciar sesión',
            'username': 'Nombre de usuario',
            'password': 'Contraseña',
            'any': 'alguna',
            'thirdparty': 'O conéctate con',
            'thirdpartyTips': 'No se puede simular en local, así que combina tu propia simulación de negocios. ! !'
        },
        'permission': {
            'addRole': 'Nuevo rol',
            'editPermission': 'Editar',
            'roles': 'Tus roles',
            'switchRoles': 'Cambiar roles',
            'tips': 'En algunos casos, el uso de v-permission no tendrá ningún efecto. Por ejemplo: Element-UI el-tab o el-table-column y otras escenas que representan dinámicamente dom. Solo puede hacer esto con v-if.',
            'delete': 'Eliminar',
            'confirm': 'Confirmar',
            'cancel': 'Cancelar'
        },
        'errorLog': {
            'tips': 'Haga clic en el ícono de error en la esquina superior derecha',
            'description': 'Ahora, el sistema de gestión es básicamente la forma del spa, mejora la experiencia del usuario, pero también aumenta la posibilidad de problemas de página, una pequeña negligencia puede conducir al bloqueo total de la página. Afortunadamente, Vue proporciona una forma de detectar excepciones de manejo, donde puede manejar errores o informar excepciones.',
            'documentation': 'Introducción de documentos'
        },
        'tagsView': {
            'refresh': 'Actualizar',
            'close': 'Cerca',
            'closeOthers': 'Cerrar otros',
            'closeAll': 'Cierra todo'
        },
        'settings': {
            'settings': 'Configuración',
            'english': 'Inglés',
            'spanish': 'Español',
            'title': 'Configuración de estilo de página',
            'theme': 'Color del tema',
            'tagsView': 'Abrir etiquetas-Vista',
            'fixedHeader': 'Encabezado fijo',
            'sidebarLogo': 'Logo de barra lateral'
        },
        'common': {
            start: 'Iniciar',
            'required': 'requerido',
            'close': 'Cerrar',
            'delete': 'Borrar',
            'accept': 'Aceptar',
            'cancel': 'Cancelar',
            'success': 'Éxito',
            'error': 'Error',
            warning: 'Warning',
            closeDialog: '¿Esta seguro de cerrar el cuadro de dialogo?',
            ok: 'Ok'
        },
        'models': {
            'search': 'Buscar'
        },
        overview: {
            configurationTitle: 'Configuración',
            details: 'Detalles',
            showPopupConfigNameColumn: 'Nombre de configuración',
            showPopupValueColumn: 'Valor',
            logTitle: 'Información de logs',
            tableColumnModelName: 'Nombre del algoritmo',
            tableColumnModelVersion: 'Versión algoritmo',
            encryption_name: 'Encriptación',
            models: 'Algoritmos',
            headerTrainView: 'Entrenar algoritmo',
            tableColumnActions: 'Acciones',
            viewModel: 'Ver configuración',
            TrainModel: 'Entrenar algoritmo',
            clearLogs: 'Limpiar logs',
            trainModelDialogTitle: 'Entrenar algoritmo: ',
            trainModelDialogQuestion: '¿Esta seguro que quiere entrenar este algoritmo?',
            editModel: 'Editar configuración',
            editModelDialogTitle: 'Editar algoritmo',
            number_of_rounds: 'Numero de rondas:',
            min_fit_clients: 'Ajuste mínimo de clientes:',
            min_available_clients: 'Minimo clientes disponible:',
            eval_metrics: 'Métricas de evaluación:',
            eval_metrics_value: 'Valor métricas de evaluación:',
            type_of_strategy: 'Tipo de estrategia',
            encryption: 'Tipo de cifrado',
            configurationStored: 'Configuración guardada',
            fieldsRequired: 'Todos los campos son obligatorios',
            ecryptionFieldsRequired: 'Los campos del Dp-Adaptive son obligatorios',
            FLTrainingstarted: 'FL Entrenamiento ha empezado',
            classification_base2_description: 'Los modelos de aprendizaje automático para problemas de clasificación binaria predicen un resultado binario (una de dos clases posibles).',
            classification_base_description: 'Los modelos de aprendizaje automático para problemas de clasificación predicen un resultado categórico (una de varias clases posibles).',
            regression_base_description: 'Los modelos de aprendizaje automático para problemas de regresión predicen un valor numérico.',
            F1: 'F1',
            F1_metric_name: 'Criterio de Evaluación',
            F1_metric_value: 'Objetivo',
            round: 'La ronda',
            successfully: ' ha sido finalizada',
            finished: 'El entrenamiento ha finalizado',
            findModel: 'puedes encontrar',
            modelText: 'modelo',
            hereDownload: 'aquí',
            trainStart: 'El entrenamiento ha empezado',
            errorTrain: 'Error en el proceso de entrenamiento',
            stopEnoughLo: 'El entrenamiento se ha detenido porque no hay suficientes clientes disponibles.',
            stopMetricTarget: 'Requisito de métrica de evaluación alcanzado',
            epoch: 'Época',
            searchBar: 'Buscar por nombre de algoritmo',
        },
        encryption_table: {
            num_sampled_clients: 'Número de clientes muestreados',
            init_clip_norm: 'Norma de clip de inicio',
            noise_multiplier: 'Multiplicador de ruido',
            server_side_noising: 'Ruido del lado del servidor',
            clip_count_stddev: 'Recuento de clips estándar',
            clip_norm_target_quantile: 'Cuantil objetivo de la norma de recorte',
            clip_norm_lr: 'Norma de clip lr'

        },
        availableModel: {
            tableColumnModelName: 'Nombre del modelo',
            tableColumnModelDescription: 'Descripción del modelo',
            tableInformationColumnModelDownload: 'Descargar modelo',
            tableInformationColumnModelDate: 'Fecha de creación',
            tableInformationColumnModelDatasetSize: 'Tamaño del conjunto de datos',
            tableInformationColumnModelFlLocalOperations: 'Operaciones locales FL',
            tableInformationColumnModelFlTrainingRounds: 'Rondas de entrenamiento FL',
            tableInformationColumnModelMse: 'F1',
            searchBar: 'Buscar por nombre de modelo',
            tittle: 'Modelos disponibles',
            models: 'Modelos',
            buttonDownload: 'Descargar',
            notAvailable: 'No Disponible',
            eval_metrics: 'Métricas de Evaluación',
            exampleDescription: 'Descripción de ejemplo'
        },
        home: {
            title: 'Bienvenido al Portal de Federated Learning de aerOS',
            description: 'Este es el Portal de Federated Learning para aerOS. Aquí puedes ver el estado de tus algoritmos de entrenamiento, ver logs y entrenar nuevos algoritmos.',
            newTraining: 'Empezar un nuevo entrenamiento',
            viewAvailableModels: 'Ver modelos disponibles'
        },
        shell: {
            header: 'Información de entrenamiento',
            subHeader: 'Aquí puedes ver la información de la formación de modelos'
        },
    }
}

const i18n = createI18n({
    locale: 'en',
    fallbackLocale: 'es',
    messages
})

export default i18n;