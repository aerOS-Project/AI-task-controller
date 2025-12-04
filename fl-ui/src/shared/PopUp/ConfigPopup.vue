<template>
    <div class="popup-overlay" v-if="visible">
      <div class="popup-container">
        <div class="popup-header">
          <h2>{{ $t('overview.configurationTitle') }}</h2>
          <span class="close" @click="closePopup">&times;</span>
        </div>
        <div class="popup-tabs">
          <button 
            v-for="(tab, index) in tabs" 
            :key="index" 
            :class="{ active: numericActiveTab === index }" 
            @click="numericActiveTab = index"
            class="tab-button"
          >
            {{ tab }}
          </button>
        </div>
        <div class="popup-body">
          <div v-if="numericActiveTab === 0">
            <ConfigForm 
              :activeTab="activeTab"
              :strategies_list="strategies_list"
              :configProperties="configProperties"
              @update:configProperties="updateConfigProperties"
            ></ConfigForm>
          </div>
          <div v-if="numericActiveTab === 1">
            <ParamsForm
              :activeTab="activeTab"
              :paramProperties="paramProperties"
              @update:paramProperties="updateParamsProperties">
            </ParamsForm>
          </div>
          <div v-if="numericActiveTab === 2">
            <EncryptForm 
            :activeTab="activeTab" 
            :model-encrypt="modelEncrypt"
            :encryptionProperties="encryptionProperties"
            @update:paramEncrypt="updateParamsEncrypt"
            @update:checkEncrypt="updateCheckEncryption"></EncryptForm>
          </div>
        </div>
        <div class="popup-footer">
          <button class="popup-button" @click="saveConfiguration(true)">Aceptar</button>
        </div>
      </div>
    </div>
  </template>
  
  <script lang="ts">
  import { defineComponent, nextTick, onMounted, ref, watch } from 'vue';
  
  import ParamsForm from '@/components/configuration/ParamsForm.vue';
  import ConfigForm from '@/components/configuration/ConfigForm.vue';
  import EncryptForm from '@/components/configuration/EncryptForm.vue';
  import OrchestratorService from '@/services/OrchestratorService';
  import RepositoryService from '@/services/RepositoryService';
  import { ModelProperties,StrategyProperties, ParamProperties, EncryptionProperties } from '@/types/ConfigurationTypes';
  import { StringToBoolean } from '@/utils/utils';
  import constants from '@/utils/constants';
  import { useSocketStore } from '@/stores/wsNotifications';
  import { useI18n } from 'vue-i18n';
  type TabType = 'config' | 'params' | 'encryption';
  export default defineComponent({
    name: 'TabbedPopup',
    components: { ConfigForm,ParamsForm,EncryptForm },
    props: {
      visible: {
        type: Boolean,
        required: true
      },
      configRowname: {
        type: String,
        required: true
      },
      selectedRow: {
        type: Object as () => Record<string, any> | null,
        required: true
      }
    },
    setup(props, { emit }) {
      // VARIABLES
      const { locale, t: $t } = useI18n();
      const socketStore = useSocketStore();
      const activeTab = ref<TabType>('config');
      const numericActiveTab = ref(0);
      const tabs = ref(['FL Configuration', 'Model Parametrization', 'Encryption']);
      const rowname = ref('')
      const strategies_list = ref<Array<StrategyProperties>>([]);
      const configProperties = ref<ModelProperties>({});
      const modelEncrypt = ref<Record<string,any>>({});
      const paramProperties = ref<ParamProperties>(constants.PARAMS_DEFAULT);
      const encryptionProperties = ref<EncryptionProperties>(constants.ENCRYPTION_DEFAULT);
      const checkEncryption = ref<boolean>(false);
      const selectedRow = ref(props.selectedRow);
      const originalConfigProperties = ref<ModelProperties>({});
      const originalParamProperties = ref<ParamProperties>(constants.PARAMS_DEFAULT);
      const originalEncryptionProperties = ref<EncryptionProperties>(constants.ENCRYPTION_DEFAULT);

      // FUNCTIONS
      /**
       * description: Close the popup
       */
      const closePopup = () => {
        configProperties.value = JSON.parse(JSON.stringify(originalConfigProperties.value));
        paramProperties.value = JSON.parse(JSON.stringify(originalParamProperties.value));
        encryptionProperties.value = JSON.parse(JSON.stringify(originalEncryptionProperties.value))
        emit('close');
      };
      /**
       * description: Get the configuration data
       * @returns 
       */
      const getConfigurationData = async () => {
        try{
          if(rowname.value !== ''){
          const response = await OrchestratorService.configurationByModel(rowname.value);
          const configurationLength = response.data.message.data.length;

          const res = await RepositoryService.getStrategies()
          strategies_list.value = res.data.message;  
          let eval_metrics = null
          let stringmetrics = ''
          switch (configurationLength) {
            case 0:
              configProperties.value = {};
              configProperties.value.stopping_target = {};
              break;
            case 1: {
              eval_metrics = response.data.message.data[0].eval_metrics;
              configProperties.value = response.data.message.data[0];
              if(typeof eval_metrics === 'object'){
                
                eval_metrics.forEach((metric: string,index:number) => {
                  stringmetrics += metric;
                  if (index < eval_metrics.length - 1) {
                    stringmetrics += ',';
                  }
                });
                configProperties.value.eval_metrics =stringmetrics;
              }
              break;
            }
            default:
              eval_metrics = response.data.message.data[configurationLength - 1].eval_metrics;
              configProperties.value = response.data.message.data[configurationLength - 1];
              if(typeof eval_metrics === 'object'){
                eval_metrics.forEach((metric: string,index:number) => {
                  stringmetrics += metric;
                  if (index < eval_metrics.length - 1) {
                    stringmetrics += ',';
                  }
                });
                configProperties.value.eval_metrics =stringmetrics;
              }
          }
          }
          
        }catch(e){
          console.log(e)
        }

      };

      /**
       * description: Get the parameters form
       */
      const getParamsForm = async () => {
        try{
          const res = await OrchestratorService.getPersistConfiguration()
          const data = res.data.message[0]
          delete data['eval_metrics_twotronics']
          delete data['optimizer_config_twotronics']
          delete data['scheduler_config_twotronics']
          delete data['warmup_config']
          paramProperties.value = data
        }catch(e){
          console.log(e)
        }
            
      }

      /**
       * description: Update the configuration properties
       * @param newModelProperties 
       */
      const updateConfigProperties = (newModelProperties: Record<string,any>) => {
        const encryption =newModelProperties['privacy-mechanisms']
        if(Object.keys(encryption).length === 0){
          modelEncrypt.value = {}
        } else {
          if(Object.prototype.hasOwnProperty.call(encryption,'homomorphic')) {
            modelEncrypt.value = {[Object.keys(encryption)[0]]:encryption['homomorphic'] }
          } else if(Object.prototype.hasOwnProperty.call(encryption,'dp-adaptive')){
            modelEncrypt.value = {[Object.keys(encryption)[0]]:encryption['dp-adaptive'] }
          }
        }
        configProperties.value = newModelProperties;
      };

      /**
       * description: Update the parameters properties
       * @param newParamProperties 
       */
      const updateParamsProperties = (newParamProperties: ParamProperties) => {
        const data = JSON.parse(JSON.stringify(newParamProperties))._value;
        paramProperties.value = data as ParamProperties;
      };

      /**
       * description: Update the encryption properties
       * @param newParamEncrypt 
       */
      const updateParamsEncrypt = (newParamEncrypt: EncryptionProperties) => {
        encryptionProperties.value = newParamEncrypt;

      };
      /**
       * description: Update the check encryption
       * @param value 
       */
      const updateCheckEncryption = (value: boolean) => {
        checkEncryption.value = value;
      };
      /**
       * description: Verify if the objects are correct
       * @param configuration 
       * @param encryption 
       * @param enc_sw 
       * @param type 
       * @returns 
       */
      const verifyObjects = (configuration:ModelProperties, encryption:EncryptionProperties, enc_sw:boolean, type:string) => {
        // No configuration set
        if (Object.keys(configuration).length === 0) {
          return false
        }
        // Configuration set but not all fields
        if (Object.keys(configuration).length !== 0 && Object.keys(configuration).length < 6) {
          return false
        }
        // No configuration set and no encryption active
        if (Object.keys(configuration).length === 0 && enc_sw === false) {
          return false
        }
        // Encryption Active, Dp-Adaptive selected but not all fields completes
        if (type === 'dp-adaptive' && Object.keys(encryption).length < 7 && enc_sw === true) {
          return false
        }

        return true
      }
      /**
       * description: Save the configuration
       */
      const saveConfiguration = async (saveCondition: boolean) => {
        try{
          // Check if the stopping_flag exists
        if(!Object.prototype.hasOwnProperty.call(configProperties.value,"stopping_flag")){configProperties.value["stopping_flag"] = false}
        // Assign the eval_metrics to the eval_metrics
        if (configProperties.value.eval_metrics && typeof configProperties.value.eval_metrics === 'string' && configProperties.value.eval_metrics.includes(',')) {
          configProperties.value['eval_metrics'] = configProperties.value.eval_metrics.split(',')
        }
        // Delete the encryption key if the encryption is dp-adaptive
        if ('encryption' in encryptionProperties.value && encryptionProperties.value.encryption === 'dp-adaptive') {
          let encr_copy = JSON.parse(JSON.stringify(encryptionProperties.value))
          delete encr_copy.encryption
          encryptionProperties.value = encr_copy
        }
        // Check if the encryption is string and convert it to boolean
        if (typeof checkEncryption.value === 'string') {
        checkEncryption.value = StringToBoolean(checkEncryption.value)
        }
        // Verify if the objects are correct
        if(verifyObjects(configProperties.value, encryptionProperties.value, checkEncryption.value, encryptionProperties.value.encryption)){
          let sendConfi = {...configProperties.value}
          if(selectedRow.value !== null){
            Object.assign(sendConfi, {
              'model_name': selectedRow.value.model_name,
              'model_id': selectedRow.value.model_id,
              'status': selectedRow.value.status,
              'model_version': selectedRow.value.model_version,
              'checked': selectedRow.value.checked,
              'meta': selectedRow.value.meta,
              'eval_metrics_value': 1,
            })
          }
          

          Object.assign(sendConfi, paramProperties);


          if(!sendConfi.stopping_flag){
            sendConfi.stopping_target = {}
          }else if(sendConfi.stopping_target){
            sendConfi['stopping_target'] = { [String(sendConfi['eval_metrics'])]: parseFloat(sendConfi['stopping_target']) };
          }

          if (checkEncryption.value) {
            switch (encryptionProperties.value.encryption) {
              case 'dp-adaptive':
                sendConfi['privacy-mechanisms'] = { 'dp-adaptive': encryptionProperties.value };
                break;
              case 'homomorphic':
                sendConfi['privacy-mechanisms'] = { 'homomorphic': {}};
                break;
            }
          }else{
            sendConfi['privacy-mechanisms'] = {};
          }
          
          delete sendConfi['__v_isRef']
          delete sendConfi['__v_isShallow']
          delete sendConfi['_rawValue']
          delete sendConfi['_value']
          if(saveCondition){
            await OrchestratorService.modelConfiguration(sendConfi)
            .catch((e) => {
              console.log(e)
              socketStore.addLog($t('socket.saveConfigError'));
            })
            .finally(() => {
              socketStore.addLog($t('socket.saveConfigSuccess'));
            })
            closePopup();
          }
          //await OrchestratorService.modelConfiguration(sendConfi)
          emit('save:configuration', sendConfi);
        }
        
        }catch(e){
          console.log(e)
        }
        
      };
      const execRequestGetData = async () => {
        await Promise.all([getConfigurationData(),getParamsForm()])
        originalConfigProperties.value = JSON.parse(JSON.stringify(configProperties.value));
        originalParamProperties.value = JSON.parse(JSON.stringify(paramProperties.value));
        originalEncryptionProperties.value = JSON.parse(JSON.stringify(encryptionProperties.value))
      }
      // WATCHERS
      /**
       * Watch the active tab and update the numericActiveTab
       */
      watch(numericActiveTab, async (newVal) => {
        switch (newVal) {
          case 0:
            activeTab.value = 'config';
            await nextTick();
            break;
          case 1:
            activeTab.value = 'params';
            await nextTick();
            break;
          case 2:
            activeTab.value = 'encryption';
            await nextTick();
            break;
        }
      });
      watch(()=> props.selectedRow,async (newval)=>{
        if(newval === null){
          return
        }
        rowname.value = newval.model_name;
        selectedRow.value = newval;
        await execRequestGetData()
        await nextTick();
        await saveConfiguration(false)
      })
      watch(()=> props.configRowname,async (newval)=>{
        rowname.value = newval;
        await execRequestGetData()
        
      })

      // LIFECYCLE HOOKS

      return {
        numericActiveTab,
        configProperties,
        paramProperties,
        encryptionProperties,    
        activeTab,
        tabs,
        strategies_list,
        rowname,
        modelEncrypt,
        updateConfigProperties,
        closePopup,
        saveConfiguration,
        updateParamsProperties,
        updateParamsEncrypt,
        getConfigurationData,
        updateCheckEncryption
        
      };
    }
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
    max-width: 700px;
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
  
  .popup-tabs {
    display: flex;
    justify-content: space-around;
    margin-top: 20px;
  }
  
  .tab-button {
    padding: 10px 20px;
    font-size: 16px;
    color: #004AAD;
    background-color: transparent;
    border: none;
    cursor: pointer;
  }
  
  .tab-button.active {
    border-bottom: 2px solid #004AAD;
    font-weight: bold;
  }
  
  .tab-button:hover {
    color: #004bad5b;
  }
  
  .popup-body {
    margin-top: 20px;
  }
  
  .popup-footer {
    display: flex;
    justify-content: flex-end;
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