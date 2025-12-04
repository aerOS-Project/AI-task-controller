export interface SelectedRow {

  visible: boolean;
    adapt_config: string;
    checked: boolean;
    client_type_id: string;
    config: Array<{
        batch_size: string;
        config_id: string;
        epochs: string;
        learning_rate: string;
        steps_per_epoch: string;
    }>;
    configuration_id: number;
    encryption: string[];
    eval_func: string;
    eval_metrics: string[];
    eval_metrics_twotronics: string[];
    meta: {
        library: string;
    };
    min_available_clients: number;
    min_fit_clients: number;
    model_id: string;
    model_name: string;
    model_version: string;
    num_classes: number;
    num_rounds: number;
    optimizer_config: {
        amsgrad: string;
        learning_rate: string;
        optimizer: string;
    };
    optimizer_config_twotronics: {
        lr: string;
        momentum: string;
        optimizer: string;
        weight_decay: string;
    };
    scheduler_config: {
        factor: string;
        min_delta: string;
        scheduler: string;
    };
    scheduler_config_twotronics: {
        gamma: string;
        scheduler: string;
        step_size: string;
    };
    server_address: string;
    shape: number[];
    status: string;
    warmup_config: {
        scheduler: string;
        scheduler_conf: {
            scheduler: string;
        };
        warmup_epochs: string;
        warmup_factor: string;
        warmup_iters: string;
    };
}

export interface TableRow {
    algorithm_name: string;
    algorithm_version: string;
    actions: { icon: string; onClick: () => void }[];
}