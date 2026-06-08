import axios from 'axios';

import { apiClient } from './client';
import type {
  DatasetSummaryResponse,
  EvaluationRequest,
  EvaluateModelResponse,
  HealthResponse,
  PredictionRequest,
  PredictionResponse,
  TrainModelRequest,
  TrainModelResponse,
} from '../types/api';

function normalizeApiError(error: unknown): Error {
  if (axios.isAxiosError(error)) {
    if (!error.response) {
      return new Error(
        'No se pudo conectar con el backend. Verifica que FastAPI esté ejecutándose.',
      );
    }

    const detail = error.response.data?.detail;
    if (typeof detail === 'string') {
      if (detail.includes('No se encontró un modelo guardado')) {
        return new Error(
          'Primero debes entrenar o cargar un modelo antes de generar predicciones.',
        );
      }

      return new Error(detail);
    }

    return new Error('Ocurrió un error al procesar la solicitud.');
  }

  return error instanceof Error
    ? error
    : new Error('Ocurrió un error inesperado en la aplicación.');
}

export async function getHealthStatus() {
  try {
    const { data } = await apiClient.get<HealthResponse>('/api/health');
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}

export async function getDatasetSummary() {
  try {
    const { data } = await apiClient.get<DatasetSummaryResponse>('/api/dataset/summary');
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}

export async function trainModel(payload: TrainModelRequest) {
  try {
    const { data } = await apiClient.post<TrainModelResponse>('/api/models/train', payload);
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}

export async function evaluateModel(params: EvaluationRequest) {
  try {
    const { data } = await apiClient.get<EvaluateModelResponse>('/api/models/evaluate', {
      params,
    });
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}

export async function generatePrediction(payload: PredictionRequest) {
  try {
    const { data } = await apiClient.post<PredictionResponse>('/api/predictions', payload);
    return data;
  } catch (error) {
    throw normalizeApiError(error);
  }
}
