import { createApp } from 'vue'
import { createPinia } from "pinia";
import VNetworkGraph from "v-network-graph"
import "v-network-graph/lib/style.css"
import App from './App.vue'
import KeycloakService from "@/services/AuthenticationService";
import routerInit from "@/router";
import axios from 'axios'
import VueAxios from 'vue-axios'
import mitt from "mitt";
import i18n from "@/lang/i18n";
import VueNativeSock from 'vue-native-websocket-vue3';
import constants from '@/utils/constants';
import {useSocketStore} from '@/stores/wsNotifications';

// Import CSS reset
import "./assets/reset.css"
import 'element-plus/dist/index.css';
import 'element-plus/theme-chalk/el-select.css';

import { library } from '@fortawesome/fontawesome-svg-core'

/* import font awesome icon component */
import { FontAwesomeIcon } from '@fortawesome/vue-fontawesome'

/* import specific icons */
import {
    faArrowRightFromBracket,
    faArrowRight,
    faArrowLeft,
    faEye,
    faEdit,
    faTrash,
    faCirclePlus,
    faPencil,
    faCircle,
    faCheck,
    faChartLine,
    faScrewdriverWrench, faCircleXmark, faXmark, faNetworkWired, faList
} from '@fortawesome/free-solid-svg-icons'

import { faCircle as regularCircle } from '@fortawesome/free-regular-svg-icons'

library.add(faArrowRight,
    faArrowLeft,
    faArrowRightFromBracket,
    faEye,
    faEdit,
    faPencil,
    faTrash,
    faCirclePlus,
    faCircle,
    faCircleXmark,
    faXmark,
    faCheck,
    faChartLine,
    faNetworkWired,
    faScrewdriverWrench,
    faList,
    regularCircle)


const pinia = createPinia();
// const emitter = mitt();
//
// const app = createApp(App)
//         .component('font-awesome-icon', FontAwesomeIcon)
//         .use(routerInit.initialization)
//         .use(pinia)
//         .use(VueAxios, axios)
//         .use(VNetworkGraph)


// App.config.globalProperties.emitter = emitter;

const renderApp = () => {
    const app = createApp(App)
        .component('font-awesome-icon', FontAwesomeIcon)
        .use(routerInit.initialization)
        .use(pinia)
        .use(VueAxios, axios)
        .use(VNetworkGraph)
        .use(i18n)
    
    const socketStore = useSocketStore();
    app.use(VueNativeSock, constants.baseWS_LOCAL, {
        store: socketStore,
        reconnection: true,
        reconnectionDelay: 3000,
        format: 'json',
        passToStoreHandler: (eventName: string, event: any) => {
            (socketStore as any)[eventName] && (socketStore as any)[eventName](event);
        }
    });
    app.mount('#app')
}

KeycloakService.CallLogin(renderApp) //TODISABLE : uncomment this line

//renderApp() // TODISABLE : comment this line