<template>
  <div class="models-view">
    <h1 class="model-header">{{ $t('availableModel.tittle') }}</h1>
    <div class="search-bar">
      <input
        type="text"
        v-model="searchTerm"
        :placeholder="$t('availableModel.searchBar')"
        class="search-input"
      />
    </div>
    <div class="table-container">
      <el-table
        ref="singleRow"
        :data="filteredTableData"
        v-loading="loadingMasterTable"
        border
        fit
        class="custom-table"
        style="width: 100%"
      >
        <el-table-column
          width="55"
          type="expand"
        >
          <template v-slot:default="{ row }">
            <el-table
              :data="row.innerTableData"
              border
              fit
              v-loading="loadingChildTable"
              class="inner-table"
              style="width: 100%"
            >
              <el-table-column
                prop="uploadDate"
                :label="$t('availableModel.tableInformationColumnModelDate')"
                width="110"
                align="center"
              />
              <el-table-column
                prop="fl_local_operations"
                :label="$t('availableModel.tableInformationColumnModelFlLocalOperations')"
                align="center"
              />
              <el-table-column
                prop="fl_training_rounds"
                :label="$t('availableModel.tableInformationColumnModelFlTrainingRounds')"
                align="center"
              />
              <el-table-column
                prop="mse"
                :label="$t('availableModel.eval_metrics')"
                align="center"
              />
              <el-table-column
                :label="$t('availableModel.tableInformationColumnModelDownload')"
                align="center"
              >
                <template v-slot="{ row }">
                  <!-- Contenedor de la celda que actúa como botón -->
                  <div
                    class="download-cell"
                    @click="downloadModel(row)"
                  >
                    {{ $t('availableModel.buttonDownload') }} <i class="el-icon-download el-icon-right" />
                  </div>
                </template>
              </el-table-column>
            </el-table>
          </template>
        </el-table-column>
        <el-table-column
          prop="name"
          :label="$t('availableModel.tableColumnModelName')"
          align="center"
        />
        <el-table-column
          prop="description"
          :label="$t('availableModel.tableColumnModelDescription')"
          align="center"
        />
      </el-table>
    </div>
  </div>
</template>

<script lang="ts">
import { defineComponent, ref, computed, onMounted } from 'vue';
import { ElTable, ElTableColumn } from 'element-plus';
import RepositoryService from '@/services/RepositoryService';
import { useI18n } from 'vue-i18n';

export default defineComponent({
  name: 'ModelsView',
  components: { ElTable, ElTableColumn },
  setup() {
    const { t: $t } = useI18n();
    const searchTerm = ref('');
    const loadingMasterTable = ref(false);
    const loadingChildTable = ref(false);
    const tableData = ref<{ columns: { label: string; value: string }[]; rows: { name: any; description: string; innerTableData: any[] }[] }>({
      columns: [
        { label: 'Model Name', value: 'name' },
        { label: 'Model Description', value: 'description' }
      ],
      rows:[]
    })


    const filteredTableData = computed(() => {
      if (!searchTerm.value) {
        return tableData.value.rows;
      }
      return tableData.value.rows.filter(row =>
        row.name.toLowerCase().includes(searchTerm.value.toLowerCase())
      );
    });

    /**
     * Function Get List
     * desc: Get the list of available models
     * 
     */
    const getList = ()=>{
      loadingMasterTable.value = true;
      RepositoryService.getAvailablesModels()
        .then((response) => {
          const filesArray = Array.from(new Set(response.data.message.map((a: any) => a.filename)))
            .map(name => {
              let description = $t('availableModel.exampleDescription');
              return {
                name: name,
                description: description,
                innerTableData: response.data.message.filter((a: any) => a.filename === name)
              };
            });
          tableData.value.rows = filesArray;
          RepositoryService.trainedConfiguration()
          .then((response) => {
            const trainedValues = response.data.message;
            tableData.value.rows.forEach((row, index) => {
              const hasConfigId = trainedValues.some((trained: any) => row.name.includes(trained.configuration_id));
              if(hasConfigId){
                const trainedModelValues = trainedValues.filter((trained: any) => row.name.includes(trained.configuration_id));
                trainedModelValues.forEach((value: any) => {
                  row.innerTableData.forEach((innerRow: any) => {
                    if(innerRow.training_id === value.training_id){
                      innerRow.fl_local_operations = value.results.min_available_clients;
                      innerRow.fl_training_rounds = value.results.rounds;
                      innerRow.mse = value.results.accuracy;
                    }
                  });
                });
              }
            })
          })
          .catch((error) => {
            console.log(error);
          });
          setTimeout(() => {
            loadingMasterTable.value = false;
          }, 1500);
        })
        .catch((error) => {
          console.log(error);
          loadingMasterTable.value = false;
        });
    }

    /**
     * Function Download Model
     * desc: Download the selected model
     * @param row {any} Selected row
     */
    const downloadModel = async (row: any) => {
      try {
        var filename = row.filename.split('/')
        var model_name = filename[1]
        var model_version = filename[2]
        var dataObj = {
          'model_name': model_name,
          'model_version': model_version,
          'training_id': row.training_id
        }
        await RepositoryService.downloadModel(dataObj)
        .then((response) => {
          b64toBlob(response.data.message).then(blob => {
            saveFile(blob, 'model.pkl')
          })
        });
      } catch (error) {
        console.log(error);
      }
    };

    /**
     * Function B64 to Blob
     * desc: Convert a base64 string to a Blob object
     * @param base64 
     * @param type 
     */
    const b64toBlob = async (base64: string, type = 'application/octet-stream') => {
      return await fetch(`data:${type};base64,${base64}`).then(res => res.blob());
    };

    /**
     * Function Save File
     * desc: Save the file in the browser
     * @param blob 
     * @param filename 
     */
    const saveFile = (blob: Blob, filename: string) => {
      const a = document.createElement('a');
      const url = window.URL.createObjectURL(blob);
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      window.URL.revokeObjectURL(url);
    };
    
    onMounted(()=>{
      getList();
    });
    return { searchTerm, filteredTableData,loadingMasterTable,loadingChildTable ,downloadModel, getList}; 
  }
});
</script>

<style scoped>
.model-header {
  color: #004AAD;
}

.models-view {
  padding: 20px;
}

.search-bar {
  margin-bottom: 20px;
}

.search-input {
  width: 100%;
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 4px;
}

.table-container {
  margin-top: 20px;
}

.custom-table {
  background-color: #f9f9f9;
}

.inner-table {
  background-color: #ffffff;
}

.el-table th, .el-table td {
  text-align: center;
  padding: 10px;
}

.el-table .el-table__header-wrapper {
  background-color: #f2f2f2;
}

.el-table .el-table__body-wrapper {
  background-color: #ffffff;
}

::v-deep .el-table th {
  color: #004AAD !important;
  font-weight: bold;
  background-color: #dddddd5c !important;
}

.download-cell {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  background-color: #004AAD;
  color: white;
  border-radius: 4px;
  padding: 8px 16px;
  cursor: pointer;
  user-select: none;
  transition: background-color 0.3s;
}

.download-cell:hover {
  background-color: #004bad5b;
  color: #034397;
  cursor: pointer;
}

.download-cell i {
  margin-left: 8px;
}
</style>