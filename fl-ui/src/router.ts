import * as VueRouter from 'vue-router';
import { ref } from 'vue';
import HomeComponent from "@/components/HomeComponent.vue";
import TrainingView from './views/TrainingView.vue';
import ModelsView from './views/ModelsView.vue';
import KeycloakService from "@/services/AuthenticationService";
import i18n from "@/lang/i18n"; // Asegúrate de importar i18n



const createRoutes = () => [
    {
        path: '/:catchAll(.*)',
        redirect: '/', 
        meta: {
            label: false,
        }
    },
    {
        path: '/',
        component: HomeComponent,
        meta: {
            label: i18n.global.t('route.home'), // Usa i18n.global.t()
        }
    },
    {
        path: '/training',
        component: TrainingView,
        meta: {
            label: i18n.global.t('route.training'),
        }
    },
    {
        path: '/models',
        component: ModelsView,
        meta: {
            label: i18n.global.t('route.models'),
        }
    },
];
const routes = ref(createRoutes());
const routerInit = VueRouter.createRouter({
    history: VueRouter.createWebHashHistory(),
    routes: routes.value
});

const updateRoutes = () => {
    const newRoutes = createRoutes();
    routerInit.getRoutes().forEach(route => {
        if (route.name) {
            routerInit.removeRoute(route.name);
        }
    });
    newRoutes.forEach(route => {
        routerInit.addRoute(route);
    });
    routes.value = newRoutes;
};

const getRoutes = () => {
    return routes.value;
}

const router = {
    initialization: routerInit,
    updateRoutes,
    getRoutes
};


export default router;
export { routes };