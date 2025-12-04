<template>
  <div id="encrypt" class="encrypt-container">
    <div class="tabs__content">
      <el-form v-if="activeTab === 'encryption'" ref="encryptionForm" :model="localEncryptionProperties" label-position="left" label-width="190px">
        <!-- ENCRYPTION -->
        <el-form-item
          :label-width="labelWidthColumn"
          :label="$t('overview.encryption_name')"
          prop="status"
        >
          <el-switch
            v-model="checkEncryption"
            active-color="#13ce66"
            :active-value="true"
            :inactive-value="false"
          />
        </el-form-item>
        <el-form-item
          v-if="checkEncryption === true"
          :label-width="labelWidthColumn"
          :label="$t('overview.encryption')"
          prop="encryption"
          :rules="{ required: true, message: $t('overview.encryption') + requiredText, trigger: 'blur' }"
        >
          <el-select
            v-model="localEncryptionProperties.encryption"
            placeholder="Type of encryption"
            class="strategy_input"
            @change="onChange"
          >
            <el-option
              v-for="item in encryptionList"
              :key="item"
              :label="item"
              :value="item"
            />
          </el-select>
        </el-form-item>
        <div v-if="showEncrypt">
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('encryption_table.num_sampled_clients')"
            prop="num_sampled_clients"
            :rules="{ required: true, message: $t('encryption_table.num_sampled_clients') + requiredText, trigger: 'blur' }"
          >
            <el-input
              v-model="localEncryptionProperties.num_sampled_clients"
              type="number"
              style="width:80%"
            />
          </el-form-item>
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('encryption_table.init_clip_norm')"
            prop="init_clip_norm"
            :rules="{ required: true, message: $t('encryption_table.init_clip_norm') + requiredText, trigger: 'blur' }"
          >
            <el-input
              v-model="localEncryptionProperties.init_clip_norm"
              type="number"
              style="width:80%"
            />
          </el-form-item>
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('encryption_table.noise_multiplier')"
            prop="noise_multiplier"
            :rules="{ required: true, message: $t('encryption_table.noise_multiplier') + requiredText, trigger: 'blur' }"
          >
            <el-input
              v-model="localEncryptionProperties.noise_multiplier"
              type="number"
              style="width:80%"
            />
          </el-form-item>
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('encryption_table.server_side_noising')"
            prop="server_side_noising"
          >
            <el-switch
              v-model="localEncryptionProperties.server_side_noising"
              active-color="#13ce66"
              :active-value="true"
              :inactive-value="false"
              @change="handleServerSideNoisingChange"
            />
          </el-form-item>
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('encryption_table.clip_count_stddev')"
            prop="clip_count_stddev"
            :rules="{ required: true, message: $t('encryption_table.clip_count_stddev') + requiredText, trigger: 'blur' }"
          >
            <el-input
              v-model="localEncryptionProperties.clip_count_stddev"
              type="number"
              style="width:80%"
            />
          </el-form-item>
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('encryption_table.clip_norm_target_quantile')"
            prop="clip_norm_target_quantile"
            :rules="{ required: true, message: $t('encryption_table.clip_norm_target_quantile') + requiredText, trigger: 'blur' }"
          >
            <el-input
              v-model="localEncryptionProperties.clip_norm_target_quantile"
              type="number"
              style="width:80%"
            />
          </el-form-item>
          <el-form-item
            :label-width="labelWidthColumn"
            :label="$t('encryption_table.clip_norm_lr')"
            prop="clip_norm_lr"
            :rules="{ required: true, message: $t('encryption_table.clip_norm_lr') + requiredText, trigger: 'blur' }"
          >
            <el-input
              v-model="localEncryptionProperties.clip_norm_lr"
              type="number"
              style="width:80%"
            />
          </el-form-item>
        </div>
      </el-form>
    </div>
  </div>
</template>

<script lang="ts">
import { defineComponent, ref, watch, onMounted } from 'vue';
import { ElForm, ElFormItem, ElInput, ElSwitch, ElSelect, ElOption } from 'element-plus';
import OrchestratorService from '@/services/OrchestratorService';
import { EncryptionProperties } from '@/types/ConfigurationTypes';

export default defineComponent({
name: 'EncryptionForm',
components: {
  ElSwitch,
  ElForm,
  ElFormItem,
  ElInput,
  ElSelect,
  ElOption
},
props: {
  activeTab: {
    type: String,
    required: true
  },
  modelEncrypt: {
    type: Object,
    required: true
  },
  encryptionProperties: {
    type: Object,
    required: true
  }
},
setup(props,{emit}) {
  // VARIABLES
  const labelWidthColumn = ref('250px');
  const requiredText = ref('');
  const localEncryptionProperties = ref<EncryptionProperties>(props.encryptionProperties as EncryptionProperties);

  const checkEncryption = ref(false);
  const showEncrypt = ref(false);
  const encryptionList = ref<string[]>([]);

  // METHODS
  const onChange = (selected: string) => {
    localEncryptionProperties.value.encryption = selected;
    showEncrypt.value = selected === 'dp-adaptive';
  };

  const handleServerSideNoisingChange = (value: boolean) => {
    localEncryptionProperties.value.server_side_noising = value;
  };

  // WATCHERS
  watch(checkEncryption, (newVal) => {
    if (!newVal) {
      showEncrypt.value = false;
    } else if (newVal && localEncryptionProperties.value.encryption === 'dp-adaptive') {
      showEncrypt.value = true;
    }
    if (props.modelEncrypt['dp-adaptive']) {
      localEncryptionProperties.value = { ...props.modelEncrypt['dp-adaptive'] };
    }
  });
  watch(() => props.encryptionProperties, (newVal) => {
    if (newVal && typeof newVal === 'object') {
      localEncryptionProperties.value = { ...newVal } as EncryptionProperties;
    }
  }, { deep: true });
  watch(localEncryptionProperties, (newVal) => {
    emit('update:paramEncrypt', newVal);
    emit('update:checkEncrypt', checkEncryption.value);
  }, { deep: true });

  // LIFECYCLE HOOKS
  onMounted(async () => {
    const res = await OrchestratorService.getModelsList();
    encryptionList.value = res.data.message[0].encryption;
  });

  return {
    labelWidthColumn,
    requiredText,
    localEncryptionProperties,
    checkEncryption,
    encryptionList,
    showEncrypt,
    onChange,
    handleServerSideNoisingChange
  };
}
});
</script>

<style scoped>
  .encrypt-container {
  height: 500px;
  max-height: 100%;
  }


  .dropdown_select {
    display: flex !important;
    flex-direction: column !important;
  }
  .encr_butt {
    background-color: white !important;
    border: none !important;
    padding: 0 !important;
  }
  .encr_opt:hover {
    cursor: pointer;
    color: #004AAD;
  }
  
  </style>