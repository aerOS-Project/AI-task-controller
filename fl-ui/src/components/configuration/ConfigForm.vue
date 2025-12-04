<template>
    <div id="config" ref="childRef" class="config-container">
      <div class="tabs__content">
        <el-form v-if="activeTab === 'config'" ref="configPropertiesRef" :model="localConfigProperties" label-position="left" label-width="210px">
          <!-- MIN FIT CLIENTS -->
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('overview.min_fit_clients')"
            prop="min_fit_clients"
            :rules="{ required: true, message: $t('overview.min_fit_clients') + requiredText, trigger: 'blur' }"
          >
            <el-input
              v-model="localConfigProperties.min_fit_clients"
              style="width:80%"
              @input="updateconfigProperties('min_fit_clients', localConfigProperties.min_fit_clients)"
            />
          </el-form-item>
          <!-- MIN AVAILABLE CLIENTS -->
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('overview.min_available_clients')"
            prop="min_available_clients"
            :rules="{ required: true, message: $t('overview.min_available_clients') + requiredText, trigger: 'blur' }"
          >
            <el-input
              v-model="localConfigProperties.min_available_clients"
              style="width:80%"
              @input="updateconfigProperties('min_available_clients', localConfigProperties.min_available_clients)"
            />
          </el-form-item>
          <!-- EVAL METRICS -->
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('overview.eval_metrics')"
            prop="eval_metrics"
            :rules="{ required: true, message: $t('overview.eval_metrics') + requiredText, trigger: 'blur' }"
          >
            <el-select
              v-model="localConfigProperties.eval_metrics"
              @change="updateconfigProperties('eval_metrics', localConfigProperties.eval_metrics)"
              :label-width="labelWidthColumn"
              placeholder="Type of evaluation"
            >
              <el-option
                v-for="item in eval_metrics_list"
                :key="item"
                :label="item"
                :value="item"
              />
            </el-select>
          </el-form-item>
          <!-- Stopping Flag -->
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('overview.F1_metric_name')"
            prop="stopping_flag"
            :rules="{ required: true, message: $t('overview.F1_metric_name') + requiredText, trigger: 'blur' }"
          >
            <el-switch
              v-model="localConfigProperties.stopping_flag"
              active-color="#13ce66"
              :active-value="true"
              :inactive-value="false"
              @change="updateconfigProperties('stopping_flag', localConfigProperties.stopping_flag)"
            />
          </el-form-item>
          <!-- Stopping Target -->
          <el-form-item
            v-if="localConfigProperties.stopping_flag === true"
            :label-width="labelWidthColumn"
            :label="$t('overview.F1_metric_value')"
            prop="stopping_target"
            :rules="{ required: true, message: $t('overview.F1_metric_value') + requiredText, trigger: 'blur' }"
            class="label_dialog"
          >
            <el-input-number
              v-model="localConfigProperties.stopping_target[localConfigProperties.eval_metrics?.toString() || '']"
              @change="updateconfigProperties('stopping_target', localConfigProperties.stopping_target[localConfigProperties.eval_metrics?.toString() || ''])"
              :precision="3"
              :step="0.001"
              style="width:80%"
            />
          </el-form-item>
          <!-- TYPE OF STRATEGY -->
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('overview.type_of_strategy')"
            prop="strategy"
            :rules="{ required: true, message: $t('overview.type_of_strategy') + requiredText, trigger: 'blur' }"
            class="strategy_label"
          >
            <el-select
              v-model="localConfigProperties.strategy"
              @change="updateconfigProperties('strategy', localConfigProperties.strategy)"
              :label-width="labelWidthColumn"
              placeholder="Type of strategy"
              class="strategy_input"
            >
              <el-option v-for="items in localStrategiesList" :key="items.strategy_id" :label="items.strategy_name" :value="items.strategy_name" />
            </el-select>
          </el-form-item>
          <!-- NUMBER OF ROUNDS -->
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('overview.number_of_rounds')"
            prop="number_of_rounds"
            :rules="{ required: true, message: $t('overview.number_of_rounds') + requiredText, trigger: 'blur' }"
          >
            <el-input
              v-model="localConfigProperties.number_of_rounds"
              @input="updateconfigProperties('number_of_rounds', localConfigProperties.number_of_rounds)"
              style="width:80%"
            />
          </el-form-item>
        </el-form>
      </div>
    </div>
  </template>
  
  <script lang="ts">
  import { defineComponent, ref, watch, onUpdated,reactive } from 'vue';
  import { ElForm, ElFormItem, ElInput, ElSelect, ElOption, ElSwitch, ElInputNumber } from 'element-plus';
  import { ModelProperties,StrategyProperties } from '@/types/ConfigurationTypes';
  export default defineComponent({
    name: 'ConfigForm',
    components: {
      ElForm,
      ElFormItem,
      ElInput,
      ElSelect,
      ElOption,
      ElSwitch,
      ElInputNumber
    },
    props: {
      activeTab: {
        type: String,
        required: true
      },
      configProperties: {
        type: Object,
        required: true
      },
      strategies_list: {
        type: Array,
        required: true
      }
    },
    setup(props,{emit}) {
      // VARIABLES
      const eval_metrics_list =['accuracy', 'F1']
      const labelWidthColumn = ref<string>('210px');
      const requiredText = ref<string>(' is required');
        const localConfigProperties = ref<ModelProperties>({ 
          ...props.configProperties as ModelProperties,
          stopping_target: props.configProperties.stopping_target || {}
        });      const localStrategiesList = ref<StrategyProperties[]>([...props.strategies_list as StrategyProperties[]]);
      const shouldEmit =ref<boolean>(false);
      // METHODS
      const updateconfigProperties: (key: string, value: any) => void = (key: string, value: any) => {
        if (key === 'stopping_target') {
          const evalMetricKey = String(localConfigProperties.value.eval_metrics);
          if (typeof localConfigProperties.value['stopping_target'] !== 'object') {
            localConfigProperties.value['stopping_target'] = {};
          }
          localConfigProperties.value['stopping_target'] = {
            ...localConfigProperties.value['stopping_target'],
            [evalMetricKey]: value || 0
          };
        } else {
          localConfigProperties.value[key] = value;
        }
        let sendConfi = localConfigProperties.value
        delete sendConfi['__v_isRef']
        delete sendConfi['_value']
        delete sendConfi['__v_isShallow']
        delete sendConfi['_rawValue']
        emit('update:configProperties', { ...sendConfi });
      };

    // WATCHERS
    watch(() => props.configProperties, (newVal) => {
      if (newVal && typeof newVal === 'object') {
        localConfigProperties.value = { ...newVal };
        shouldEmit.value = true;
      }
    }, { deep: true });

    watch(() => props.strategies_list, (newVal) => {
      if (Array.isArray(newVal)) {
        localStrategiesList.value = [...newVal as StrategyProperties[]];
      }
    }, { deep: true });

    // LIFECYCLE HOOKS
      return {
        labelWidthColumn,
        requiredText,
        eval_metrics_list,
        localConfigProperties,
        localStrategiesList,
        updateconfigProperties,
      };
    }
  });
  </script>
  
  <style scoped>
  .config-container{
    height: 500px;
    max-height: 100%;
    flex-direction: column;
    justify-content: space-between;
  }
  .el-form{
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    height: 500px;
  }
  .el-form-item {
    display: flex;
    justify-content: space-between;
    align-items: left;
  }

  .el-form-item__content {
    display: none;
  }
  .el-select{
    width: 80%;
  }
  .label_dialog {
    margin-top: 20px;
  }
  
  .strategy_label {
    margin-top: 20px;
  }
  
  .strategy_input {
    width: 80%;
  }
  </style>