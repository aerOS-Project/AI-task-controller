export interface ModelProperties {
    [key: string]: any;
    eval_metrics?: string[] | string;
}
export interface StrategyProperties {
    strategy_id: number;
    strategy_name: string
}
export interface EncryptionProperties {
    encryption: string;
    num_sampled_clients: number;
    init_clip_norm: number;
    noise_multiplier: number;
    server_side_noising: boolean;
    clip_count_stddev: number;
    clip_norm_target_quantile: number;
    clip_norm_lr: number;
}
export interface ParamProperties {
    client_type_id: string;
    server_address: string;
    eval_func: string;
    num_classes: string;
    shape: number[];
    config: {
        config_id: string;
        batch_size: number;
        steps_per_epoch: number;
        epochs: number;
        learning_rate: number;
    }[];
    optimizer_config: {
        optimizer: string;
        learning_rate: number;
        amsgrad: boolean;
        lr: number;
        momentum: number;
        weight_decay: number;
    };
    scheduler_config: {
        scheduler: string;
        factor: number;
        min_delta: number;
        step_size: number;
        gamma: number;
    };
    warmup_config: {
        scheduler: string;
        warmup_iters: number;
        warmup_epochs: number;
        warmup_factor: number;
        scheduler_conf: {
            scheduler: string;
        };
    };
    adapt_config: string;
    min_eval_clients: string;
}