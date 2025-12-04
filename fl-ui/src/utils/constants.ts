/*eslint no-undef: "error"*/
import {config} from '../config';
import i18n from '@/lang/i18n';
const apiHostName = (!config.FL_GUI_API_HOST_NAME.includes('VALUE')) ? config.FL_GUI_API_HOST_NAME : '130.0.1.21';
const apiPort = (!config.FL_GUI_API_PORT.includes('VALUE')) ? config.FL_GUI_API_PORT : 31000;
const apiWsPort = (!config.FL_GUI_API_WS_PORT.includes('VALUE')) ? config.FL_GUI_API_WS_PORT : 31010;

export default {
// base URL of our API
baseURL_LOCAL: `http://${apiHostName}:${apiPort}`,
baseWS_LOCAL: `ws://${apiHostName}:${apiWsPort}/websockets`,
// methods petition API
METHOD_GET: 'GET' as const,
METHOD_POST: 'POST' as const,
METHOD_PUT: 'PUT'as const,
METHOD_DELETE: 'DELETE'as const,
METHOD_PATCH: 'PATCH'as const,
// attributes for petitions
Application_Json: 'application/json'as const,
Fiware_Service: 'metadata'as const,
// Results petitions
OK: 'OK',
// Type of message for Modal Dialog
SUCCESS_MESSAGE_TYPE: 'success',
WARNING_MESSAGE_TYPE: 'warning',
ERROR_MESSAGE_TYPE: 'error',
PARAMS_DEFAULT: {
    client_type_id: '',
    server_address: '',
    eval_func: '',
    num_classes: '',
    shape: [0, 0, 0],
    config: [
        {
        config_id: '',
        batch_size: 0,
        steps_per_epoch: 0,
        epochs: 0,
        learning_rate: 0
        }
    ],
    optimizer_config: {
        optimizer: '',
        learning_rate: 0,
        amsgrad: false,
        lr: 0,
        momentum: 0,
        weight_decay: 0
    },
    scheduler_config: {
        scheduler: '',
        factor: 0,
        min_delta: 0,
        step_size: 0,
        gamma: 0
    },
    warmup_config: {
        scheduler: '',
        warmup_iters: 0,
        warmup_epochs: 0,
        warmup_factor: 0,
        scheduler_conf: {
        scheduler: ''
        }
    },
    adapt_config: '',
    min_eval_clients: ''
},
ENCRYPTION_DEFAULT: {
    encryption: '',
    num_sampled_clients: 0,
    init_clip_norm: 0,
    noise_multiplier: 0,
    server_side_noising: false,
    clip_count_stddev: 0,
    clip_norm_target_quantile: 0,
    clip_norm_lr: 0
  },
ALGORITHM_COLUMS :[
    { label: i18n.global.t('overview.tableColumnModelName'), value: 'algorithm_name' },
    { label: i18n.global.t('overview.tableColumnModelVersion'), value: 'algorithm_version' },
    { label: i18n.global.t('overview.tableColumnActions'), value: 'actions', hasActions: true }
    ]
};