export type ModelType = 'rnn' | 'lstm';

export interface HealthResponse {
  status: string;
  app_name: string;
  version: string;
}

export interface DatasetSummaryResponse {
  file_name: string;
  rows: number;
  columns: string[];
  min_datetime: string;
  max_datetime: string;
  null_values: Record<string, number>;
  sample_rows: Record<string, unknown>[];
}

export interface TrainModelRequest {
  model_type: ModelType;
  window_size: number;
  epochs: number;
  batch_size: number;
  train_split: number;
}

export interface TrainModelResponse {
  model_type: ModelType;
  parameters: Record<string, string | number>;
  training_metrics: Record<string, number | null>;
  model_path: string;
  scaler_path: string;
  metadata_path: string;
  reused_existing: boolean;
}

export interface EvaluationRequest {
  model_type: ModelType;
  window_size: number;
}

export interface EvaluateModelResponse {
  model_type: ModelType;
  window_size: number;
  model_path: string;
  metrics: Record<string, number | null>;
}

export interface PredictionRequest {
  model_type: ModelType;
  window_size: number;
  horizon: number;
}

export interface PredictionResponse {
  model_type: ModelType;
  window_size: number;
  horizon: number;
  unit: string;
  future_timestamps: string[];
  predicted_values: number[];
}
