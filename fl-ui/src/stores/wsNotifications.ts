import { defineStore } from 'pinia';
import {useToastsStore} from "@/stores/toasts";
import i18n from '@/lang/i18n';
export const useSocketStore = defineStore('wsNotifications', {
    state: () => ({
        socket: {
            isConnected: false,
            message: '',
            reconnectError: false,
            errorMessage: '',
            logs: [] as string[]
        }
    }),
    actions: {
        SOCKET_onopen(event: any) {
            this.socket.isConnected = true;
            const toastStore = useToastsStore();
            toastStore.appendToast({
                label: i18n.global.t('socket.connected').toString(),
                success: true,
                autoRemove: true
            });
        },
        SOCKET_onclose(event: any) {
            this.socket.isConnected = false;
            const toastStore = useToastsStore();
            toastStore.appendToast({
                label: i18n.global.t('socket.disconnected').toString(),
                success: false,
                autoRemove: true
            });
        },
        SOCKET_onerror(event: any) {
            this.socket.errorMessage = event.data;
            const toastStore = useToastsStore();
            toastStore.appendToast({
                label: event.data,
                success: false,
                autoRemove: true
            });
        },
        SOCKET_onmessage(message: any) {
            this.socket.message = message.data;
            this.socket.logs.push(message.data);
            const toastStore = useToastsStore();
            toastStore.appendToast({
                label: message.data,
                success: true,
                autoRemove: true
            });
            
        },
        addLog(log: string) {
            this.socket.logs.push(log);
        },
        clearLogs() {  
            this.socket.logs = [];
        }
    },
    getters: {
        getSocketMessage: (state) => state.socket.message,
        getSocketStatus: (state) => state.socket.isConnected,
        getSocketError: (state) => state.socket.errorMessage,
        getSocketLogs: (state) => state.socket.logs
    }
});