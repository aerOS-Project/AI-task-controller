<template>
    <div class="popup-overlay" v-if="visible">
      <div class="popup-container">
        <div class="popup-header">
          <h2>{{$t('overview.trainModelDialogTitle')}} {{ algorithm_name }}</h2>
          <span class="close" @click="closePopup">&times;</span>
        </div>
        <div class="popup-body">
          <p>{{ $t('overview.trainModelDialogQuestion') }}</p>
        </div>
        <div class="popup-footer">
          <button class="popup-button" @click="trainAlgorithm">{{ $t('common.accept') }}</button>
          <button class="popup-button" @click="closePopup">{{ $t('common.cancel') }}</button>
        </div>
      </div>
    </div>
  </template>
  
  <script lang="ts">
  import { defineComponent,ref,watch } from 'vue';
  import OrchestratorService from '@/services/OrchestratorService';
  import { useToastsStore } from '@/stores/toasts';
  import { useSocketStore } from '@/stores/wsNotifications';
  export default defineComponent({
    name: 'TrainPopup',
    props: {
      visible: {
        type: Boolean,
        required: true
      },
      algorithm_name: {
        type: String,
        required: true
      },
      configToTrain: {
        type: Object,
        required: true
      }
    },
    setup(props,{emit}) {
      // Variables
      const configToTrain = ref<any>(props.configToTrain);
      const socketStore = useSocketStore();
      // Methods
      const trainAlgorithm = async () => {
        const toastStore = useToastsStore();
        try {
          toastStore.appendToast({
            label:'Starting training algorithm',
            success: true,
            autoRemove: true
          })
          socketStore.addLog('Starting training algorithm');
          delete configToTrain.value.dep;
          await OrchestratorService.startTrainingModel(configToTrain.value).then((res) => {
            if(res.data.message.close){
              emit('close');
            }
          });

        } catch (error) {
          toastStore.appendToast({
            label:'Error during the training process',
            success: false,
            autoRemove: true
          })
          socketStore.addLog('Error during the training process');
        }
      }

      // Watchers
      watch(() => props.configToTrain, (newValue) => {
        configToTrain.value = newValue;
      });
      return{
        trainAlgorithm
      }

    },
    methods: {
      accept() {
        // Lógica para aceptar
        
        this.$emit('close');
      },
      closePopup() {
        this.$emit('close');
      }
    },
  });
  </script>
  
  <style scoped>
  .popup-overlay {
    display: flex;
    justify-content: center;
    align-items: center;
    position: fixed;
    z-index: 1;
    left: 0;
    top: 0;
    width: 100%;
    height: 100%;
    overflow: auto;
    background-color: rgba(0, 0, 0, 0.4);
  }
  
  .popup-container {
    background-color: #fefefe;
    margin: auto;
    padding: 20px;
    border: 1px solid #888;
    width: 80%;
    max-width: 600px;
    border-radius: 8px;
  }
  
  .popup-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  
  .popup-header h2 {
    color: #004AAD;
  }
  
  .popup-header .close {
    color: #aaa;
    font-size: 28px;
    font-weight: bold;
    cursor: pointer;
  }
  
  .popup-header .close:hover,
  .popup-header .close:focus {
    color: black;
    text-decoration: none;
  }
  
  .popup-body p {
    color: #333;
  }
  
  .popup-footer {
    display: flex;
    justify-content: space-around;
    gap: 10px;
    margin-top: 20px;
  }
  
  .popup-button {
    padding: 10px 20px;
    font-size: 16px;
    color: #fff;
    background-color: #004AAD;
    border: none;
    border-radius: 4px;
    cursor: pointer;
  }
  
  .popup-button:hover {
    background-color: #004bad5b;
    color: #034397;
    cursor: pointer;
  }
  </style>