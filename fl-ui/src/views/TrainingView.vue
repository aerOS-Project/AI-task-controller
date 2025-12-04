<template>
    <h1 class="training-header">{{ $t('overview.headerTrainView') }}</h1>
    <div class="training-container">
        <div class="search-bar">
            <input v-model="searchTerm" :placeholder="$t('overview.searchBar')" class="search-input" />
            <button class="train-button" :disabled="disabledTrainButton" @click="showTrainPopup">{{$t('overview.TrainModel')}}</button>
            <button class="clear-logs-button" :disabled="disabledLogsButton" @click="clearLogs">{{$t('overview.clearLogs')}}</button>
        </div>
        <div class="table-container">
            <DataTable :data="filteredData" :loading="loadingTable" @row-selected="detectRowSelected"></DataTable>
            <LogViewer :logs="logs" />
        </div>
        <ShowConfigPopup 
        v-if="isShowConfigPopupVisible"
        :visible="isShowConfigPopupVisible"
        :data="popupData"
        @close="isShowConfigPopupVisible = false" />

        <TrainPopup 
        :visible="isTrainPopupVisible"
        :algorithm_name="rowName"
        :configToTrain="configToTrain"
        @close="isTrainPopupVisible = false"></TrainPopup>

        <ConfigPopup :visible="isConfigPopupVisible"
        :configRowname="sendConfigRowname"
        :selectedRow="selectedRow"
        @save:configuration="saveConfigurationToTrain"
        @close="isConfigPopupVisible = false"></ConfigPopup>
      </div>
  </template>
  
  <script lang="ts">
  import { defineComponent, ref, computed, onMounted,watch } from 'vue';
  import DataTable from '@/shared/DataTable/DataTable.vue';
  import ShowConfigPopup from '@/shared/PopUp/ShowConfigPopup.vue';
  import ConfigPopup from '@/shared/PopUp/ConfigPopup.vue';
  import LogViewer from '@/components/LogViewer.vue';
  import TrainPopup from '@/shared/PopUp/TrainPopup.vue';
  import OrchestratorService from '@/services/OrchestratorService';
  import { SelectedRow, TableRow } from '@/types/TrainingTypes';
  import constants from '@/utils/constants';
  import { useSocketStore } from '@/stores/wsNotifications';
  import { useI18n } from 'vue-i18n';
  export default defineComponent({
    name: 'TrainingView',
    components: { DataTable, ShowConfigPopup, LogViewer, TrainPopup, ConfigPopup},
    setup() {
        /**
         * Definition of the data
         */
         const { locale, t: $t } = useI18n();
        const socketStore = useSocketStore();
        const isTrainPopupVisible = ref(false);
        const isShowConfigPopupVisible = ref(false);
        const isConfigPopupVisible = ref(false);
        const popupData = ref<{ header: string; content: Record<string, string> }>({ header: '', content: {} });
        const selectedRow = ref<SelectedRow | null>(null);
        const tableRowSelected = ref<TableRow | null>(null);
        const loadingTable = ref(false);
        const rowName = ref('');
        const sendConfigRowname = ref<string>('');
        const configToTrain = ref<any>({});
        const disabledTrainButton = ref(true);
        const disabledLogsButton = ref(false);
        const tableData = ref<{ columns: { label: string; value: string; hasActions?: boolean }[]; rows: TableRow[] }>({
            columns: constants.ALGORITHM_COLUMS ,
            rows: [
            ]
        });

        const searchTerm = ref('');
        const logs = ref<string[]>([]);
        const filteredData = computed(() => {
            if (!searchTerm.value) {
            return tableData.value;
            }
            return {
            columns: tableData.value.columns,
            rows: tableData.value.rows.filter(row =>
                row.algorithm_name.toLowerCase().includes(searchTerm.value.toLowerCase())
            )
            };
        });

        /**
         * Functions
         */
        const getList = async () => {
            loadingTable.value = true;
            const response = await OrchestratorService.getModelsList()
            response.data.message.forEach((model: any) => {
                model.checked = false;
                tableData.value.rows.push({
                    algorithm_name: model.model_name,
                    algorithm_version: model.model_version,
                    actions: [
                        { icon: 'edit', onClick: () => configPopup(model) },
                        { icon: 'eye', onClick: () => handleRowSelected(model) }
                    ]
                });
            });
            loadingTable.value = false;
        };
        const getShowConfiguration = async ()=>{
            try{
                if(selectedRow.value !== null){
                    const response = await OrchestratorService.getShowConfiguration({'model_name':selectedRow.value.model_name});
                    return response.data.message;
                }
                
            }catch(e){
                console.error(e);
            }
        }
        const showTrainPopup = () => {
            if(selectedRow.value !== null){
                isTrainPopupVisible.value = true;
            }
            
        };
        const showPopup = async() => {
            const showConfig = await getShowConfiguration();
            if(tableRowSelected.value !== null){
                popupData.value = { 
                    header: `${tableRowSelected.value.algorithm_name} ${$t('overview.details')}`,
                    content: showConfig 
                };
                isShowConfigPopupVisible.value = true;
            }
            
            
            
        };
        const configPopup = (row:any) => {
            selectedRow.value = JSON.parse(JSON.stringify(row));
            sendConfigRowname.value = row.model_name;
            isConfigPopupVisible.value = true;
        };
        const handleRowSelected = (row: any) => {
            rowName.value = row.model_name;
            selectedRow.value = JSON.parse(JSON.stringify(row));
            if(selectedRow.value !== null){
                disabledTrainButton.value = false;
            }
            showPopup();
        };
        const saveConfigurationToTrain = (config: any) => {
            configToTrain.value = config;
        };
        const detectRowSelected = (row: any) => {   
            rowName.value = row.algorithm_name;
            tableRowSelected.value = JSON.parse(JSON.stringify(row));
            if(selectedRow.value !== null){
                disabledTrainButton.value = false;
            }
        };
        const clearLogs = () => {
            socketStore.clearLogs();
            disabledLogsButton.value = true;
        };
        
        // Watchers
        watch(() => socketStore.$state.socket.logs, (newValue) => {
            if(newValue.length > 0){  
                disabledLogsButton.value = false;
            }else{
                disabledLogsButton.value = true;
            }
            logs.value = newValue;
        },{deep:true});
        watch(locale, () => {
            tableData.value.columns = [
                { label: $t('overview.tableColumnModelName'), value: 'algorithm_name' },
                { label: $t('overview.tableColumnModelVersion'), value: 'algorithm_version' },
                { label: $t('overview.tableColumnActions'), value: 'actions', hasActions: true }
            ];
        });
        // Lifecycle hooks
        onMounted(() => {
            getList();
            logs.value = socketStore.getSocketLogs;
        });
        return { 
            tableData,
            searchTerm,
            filteredData,
            popupData,
            loadingTable,
            isShowConfigPopupVisible,
            logs, 
            isTrainPopupVisible,
            isConfigPopupVisible,
            rowName,
            sendConfigRowname,
            selectedRow,
            configToTrain,
            disabledTrainButton,
            disabledLogsButton,
            showTrainPopup,
            showPopup,
            handleRowSelected,
            clearLogs,
            configPopup,
            getList,
            getShowConfiguration,
            saveConfigurationToTrain,
            detectRowSelected
            
        };
      }
  });
  </script>
  
  <style scoped>
  .training-header{
    color:#004AAD
  }
  .training-container{
    padding-top: inherit;
  }
  .search-bar {
    display: flex;
    align-items: center;
    margin-bottom: 20px;
    padding: 0 10px 0 10px;
  }
  
  .search-input {
    padding: 10px;
    font-size: 16px;
    border: 1px solid #ccc;
    border-radius: 4px;
    margin-right: 10px;
    width: 86.8%;
  }
  
  .train-button {
    width: 13%;
    padding: 10px 20px;
    font-size: 16px;
    color: #fff;
    background-color: #004AAD;
    border: none;
    border-radius: 4px;
    cursor: pointer;
  }
  
  .train-button:disabled {
    background-color: #ccc;
    color: #fff;
    cursor: not-allowed;
  }
  .train-button:hover:enabled {
    background-color: #004bad5b;
    color: #034397;
    cursor: pointer;
  }
  .table-container{
    padding: 0 10px 0 10px;
  }
  .clear-logs-button {
    width: 13%;
    padding: 10px 20px;
    font-size: 16px;
    color: #fff;
    background-color: #004AAD;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    margin-left: 10px;
  }
  .clear-logs-button:disabled {
    background-color: #ccc;
    color: #fff;
    cursor: not-allowed;
  }
  </style>