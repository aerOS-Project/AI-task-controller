<template>
    <div id="parametrization" ref="parametrizationRef" class="param-container">
        <div class="tabs__content">
            <div v-if="activeTab === 'params'" class="flex-container">
                <p class="head">It is recommended to be modified by an expert</p>
                <el-switch
                    v-model="checkParam"
                    class="switch_head"
                    active-color="#13ce66"
                    active-value="true"
                    inactive-value="false"
                />
            </div>
            <el-form v-if="activeTab === 'params'" ref="paramForm" :model="localParamProperties" :disabled="disabled_form" label-position="left" label-width="190px" style="margin-left:50px;">
<!-- Client Type Id -->
            <el-form-item
                :label-width="label_widthColumn"
                :label="'Client Type Id'"
                prop="client_type_id"
                :rules="{ required: true, message: 'Client Type Id' + requiredText, trigger: 'blur' }"
                >
                    <el-input
                        v-model="localParamProperties.client_type_id"
                        style="width:80%"
                    />
                </el-form-item>
                <!-- 'Server Address' -->
                <el-form-item
                :label-width="label_widthColumn"
                :label="'Server Address'"
                prop="server_address"
                :rules="{ required: true, message: 'Server Address' + requiredText, trigger: 'blur' }"
                >
                <el-input
                    v-model="localParamProperties.server_address"
                    style="width:80%"
                />
                </el-form-item>
                <!-- 'Evaluation Function' -->
                <el-form-item
                :label-width="label_widthColumn"
                :label="'Evaluation Function'"
                prop="eval_func"
                :rules="{ required: true, message: 'Evaluation Function' + requiredText, trigger: 'blur' }"
                >
                <el-input
                    v-model="localParamProperties.eval_func"
                    style="width:80%"
                />
                </el-form-item>
                <!-- 'Number Of Classes' -->
                <el-form-item
                :label-width="label_widthColumn"
                :label="'Number Of Classes'"
                prop="num_classes"
                :rules="{ required: true, message: 'Number Of Classes' + requiredText, trigger: 'blur' }"
                class="label_dialog"
                >
                <el-input
                    v-model="localParamProperties.num_classes"
                    style="width:80%"
                />
                </el-form-item>
                <!-- 'Shape' -->
                <el-form-item
                :label-with="label_widthColumn"
                :label="'Shape'"
                prop="shape"
                :rules="{ required: true, message: 'Shape' + requiredText, trigger: 'blur' }"
                >
                <div class="flex-container">
                    <el-input-number v-model="localParamProperties.shape[0]" style="width:26.6%" />
                    <el-input-number v-model="localParamProperties.shape[1]" style="width:26.8%" />
                    <el-input-number v-model="localParamProperties.shape[2]" style="width:26.6%" />
                </div>
                </el-form-item>
                <!-- 'Client Configuration' -->
                <el-form-item
                :label-width="label_widthColumn"
                :label="'Client Configuration'"
                prop="config"
                :rules="{ required: true, message: 'Client Configuration' + requiredText, trigger: 'blur' }"
                >
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Configuration Id'"
                    prop="config_id"
                    :rules="{ required: true, message: 'Configuration Id' + requiredText, trigger: 'blur' }"
                >
                    <el-input v-model="localParamProperties.config[0].config_id" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Batch Size'"
                    prop="batch_size"
                    :rules="{ required: true, message: 'Batch Size' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.config[0].batch_size" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Steps Per Epoch'"
                    prop="steps_per_epoch"
                    :rules="{ required: true, message: 'Steps Per Epochs' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.config[0].steps_per_epoch" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Epochs'"
                    prop="epochs"
                    :rules="{ required: true, message: 'Epochs' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.config[0].epochs" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Learning Rate'"
                    prop="learning_rate"
                    :rules="{ required: true, message: 'Learning Rate' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.config[0].learning_rate" style="width:76.65%" />
                </el-form-item>
                </el-form-item>
                <!-- 'Optimizer Configuration' -->
                <el-form-item
                :label-width="label_widthColumn"
                :label="'Optimizer Configuration'"
                prop="optimizer_config"
                :rules="{ required: true, message: 'Optimizer Configuration' + requiredText, trigger: 'blur' }"
                >
                <!-- 'Keras Optimizer Configuration' -->
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Optimizer'"
                    prop="optimizer"
                    :rules="{ required: true, message: 'Optimizer' + requiredText, trigger: 'blur' }"
                >
                    <el-input v-model="localParamProperties.optimizer_config.optimizer" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    v-if="!changeConfig"
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Learning Rate'"
                    prop="learning_rate"
                    :rules="{ required: true, message: 'Learning Rate' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.optimizer_config.learning_rate" :precision="3" :step="0.001" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    v-if="!changeConfig"
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Amsgrad'"
                    prop="amsgrad"
                    :rules="{ required: true, message: 'Amsgrad' + requiredText, trigger: 'blur' }"
                >
                    <el-input v-model="localParamProperties.optimizer_config.amsgrad" style="width:76.65%" />
                </el-form-item>

                <!-- 'TwoTronics Optimizer Configuration' -->
                <el-form-item
                    v-if="changeConfig"
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'LR'"
                    prop="LR"
                    :rules="{ required: true, message: 'LR' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.optimizer_config.lr" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    v-if="changeConfig"
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Momentum'"
                    prop="momentum"
                    :rules="{ required: true, message: 'Momentum' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.optimizer_config.momentum" :precision="3" :step="0.001" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    v-if="changeConfig"
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Weight Decay'"
                    prop="weight_decay"
                    :rules="{ required: true, message: 'Weight Decay' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.optimizer_config.weight_decay" style="width:76.65%" />
                </el-form-item>
                </el-form-item>
                <!-- 'Scheduler Configuration' -->
                <el-form-item
                :label-width="label_widthColumn"
                :label="'Scheduler Configuration'"
                prop="scheduler_config"
                :rules="{ required: true, message: 'Scheduler Configuration' + requiredText, trigger: 'blur' }"
                >
                <!-- 'Keras Scheduler Configuration' -->
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Scheduler'"
                    prop="scheduler"
                    :rules="{ required: true, message: 'Scheduler' + requiredText, trigger: 'blur' }"
                >
                    <el-input v-model="localParamProperties.scheduler_config.scheduler" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    v-if="!changeConfig"
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Factor'"
                    prop="factor"
                    :rules="{ required: true, message: 'Factor' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.scheduler_config.factor" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    v-if="!changeConfig"
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Min Delta'"
                    prop="min_delta"
                    :rules="{ required: true, message: 'Min Delta' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.scheduler_config.min_delta" style="width:76.65%" />
                </el-form-item>

                <!-- 'TwoTronics Scheduler Configuration' -->
                <el-form-item
                    v-if="changeConfig"
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Step Size'"
                    prop="step_size"
                    :rules="{ required: true, message: 'Step Size' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.scheduler_config.step_size" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    v-if="changeConfig"
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Gamma'"
                    prop="gamma"
                    :rules="{ required: true, message: 'Gamma' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.scheduler_config.gamma" style="width:76.65%" />
                </el-form-item>
                </el-form-item>
                <!-- 'Twotronic Warmup Configuration' -->
                <el-form-item
                v-if="changeConfig"
                :label-width="label_widthColumn"
                :label="'Warmup Configuration'"
                prop="warmup_config"
                :rules="{ required: true, message: 'Warmup Configuration' + requiredText, trigger: 'blur' }"
                >
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Scheduler'"
                    prop="scheduler"
                    :rules="{ required: true, message: 'Scheduler' + requiredText, trigger: 'blur' }"
                >
                    <el-input v-model="localParamProperties.warmup_config.scheduler" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Warmup Iters'"
                    prop="warmup_iters"
                    :rules="{ required: true, message: 'Warmup Iters' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.warmup_config.warmup_iters" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Warmup Epochs'"
                    prop="warmup_epochs"
                    :rules="{ required: true, message: 'Warmpup Epochs' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.warmup_config.warmup_epochs" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    class="obj_param"
                    :label-width="label_widthColumn"
                    :label="'Warmup Factor'"
                    prop="warmup_factor"
                    :rules="{ required: true, message: 'Warmpup Factor' + requiredText, trigger: 'blur' }"
                >
                    <el-input-number v-model="localParamProperties.warmup_config.warmup_factor" style="width:76.65%" />
                </el-form-item>
                <el-form-item
                    :label-width="label_widthColumn"
                    :label="'Scheduler Configuration'"
                    prop="scheduler_conf"
                    :rules="{ required: true, message: 'Scheduler Configuration' + requiredText, trigger: 'blur' }"
                >
                    <el-input v-model="localParamProperties.warmup_config.scheduler_conf.scheduler" style="width:76.65%" />
                </el-form-item>

                </el-form-item>

                <!-- 'Adapt Configuration' -->
                <el-form-item
                :label-width="label_widthColumn"
                :label="'Adapt Configuration'"
                prop="adapt_config"
                :rules="{ required: true, message: 'Adapt Configuration' + requiredText, trigger: 'blur' }"
                >
                <el-input
                    v-model="localParamProperties.adapt_config"
                    style="width:80%"
                />
                </el-form-item>
                <!-- 'Min Evaluate Clients' -->
                <el-form-item
                :label-width="label_widthColumn"
                :label="'Min Evaluate Clients'"
                prop="min_eval_clients"
                :rules="{ required: true, message: 'Min Evaluate Clients' + requiredText, trigger: 'blur' }"
                >
                <el-input
                    v-model="localParamProperties.min_eval_clients"
                    style="width:80%"
                />
                </el-form-item>

            </el-form>
        </div>
  </div>
</template>

<script lang="ts">
import { defineComponent,ref, watch, onUpdated } from 'vue';
import { ElForm, ElFormItem, ElInput, ElSwitch, ElInputNumber } from 'element-plus';
import OrchestratorService from '@/services/OrchestratorService';
import { StringToBoolean } from '@/utils/utils';
export default defineComponent({
    name: 'ParamsForm',
    components: {
        ElSwitch,
        ElForm,
        ElFormItem,
        ElInput,
        ElInputNumber
    },
    props: {
        activeTab: {
            type: String,
            required: true
        },
        paramProperties: {
            type: Object,
            required: true
        }
    },
    setup(props,{emit}) {
        const localParamProperties = ref({...props.paramProperties});
        const paramForm = ref(null);
        const strategy_list= ref(['fedavg', 'qfedavg', 'fault-tolerant-fedavg'])
        const label_widthColumn= ref('190px')
        const requiredText= ref('')
        const checkParam= ref(false)
        const disabled_form= ref(true)
        const changeConfig= ref(false)
        const shouldUpdate = ref(false)

        // FUNCTIONS
        
        // WATCHERS
        watch( checkParam, (newVal) => {
            const bool = StringToBoolean(newVal.toString())
            if (bool === true) {
                disabled_form.value = false
            } else if (bool === false) {
                disabled_form.value = true
            }
        });
        watch(()=>props.paramProperties, (newVal) => {
                if(JSON.stringify(newVal) !== JSON.stringify(localParamProperties.value)){
                    localParamProperties.value = { ...newVal };
                    shouldUpdate.value = true;
                }
        },{deep:true});
        watch(()=>localParamProperties, (newVal) => {
            if(shouldUpdate.value){
                emit('update:paramProperties', newVal);
            }
        },{deep:true});
        // LIFECYCLE HOOKS
        
        return {
            localParamProperties,
            strategy_list,
            label_widthColumn,
            requiredText,
            checkParam,
            disabled_form,
            changeConfig,
            paramForm
            
        };
    },
});
</script>

<style scoped>
.param-container{
    height: 500px;
    max-height: 100%;
    overflow-y: auto;
}
.tabs__content {
    background: #fff;
    /* padding: 1rem; */
    border-radius: 0 0.5rem 0.5rem 0.5rem;
    overflow-y: auto;
    
}
.flex-container{
    display: flex;
    flex-direction: row;
    justify-content: center;
}
.obj_param{
    padding-bottom: 20px;
}
.head{
    color: red;
    font-style: italic;
    align-items: start;
    padding-right: 10px;
}
.switch_head{
    top: -4px;
}
</style>