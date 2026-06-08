import type { ModelType, PredictionResponse } from '../types/api';

export function formatModelType(modelType: ModelType) {
  return modelType.toUpperCase();
}

export function formatDateTime(value: string) {
  return new Intl.DateTimeFormat('es-MX', {
    dateStyle: 'medium',
    timeStyle: 'short',
  }).format(new Date(value));
}

export function formatNumber(value: number, maximumFractionDigits = 2) {
  return new Intl.NumberFormat('es-MX', {
    maximumFractionDigits,
  }).format(value);
}

export function formatPercent(value: number) {
  return new Intl.NumberFormat('es-MX', {
    style: 'percent',
    maximumFractionDigits: 0,
  }).format(value);
}

export function buildPredictionRows(prediction: PredictionResponse) {
  return prediction.future_timestamps.map((timestamp, index) => ({
    timestamp,
    label: formatDateTime(timestamp),
    value: prediction.predicted_values[index] ?? 0,
  }));
}
