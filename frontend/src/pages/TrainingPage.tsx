import { useState } from 'react';

import { evaluateModel, trainModel } from '../api/energyApi';
import { InfoCard } from '../components/cards/InfoCard';
import { MetricCard } from '../components/cards/MetricCard';
import { AlertMessage } from '../components/feedback/AlertMessage';
import { LoadingSpinner } from '../components/feedback/LoadingSpinner';
import { EvaluationForm } from '../components/forms/EvaluationForm';
import { TrainingForm } from '../components/forms/TrainingForm';
import { KeyValueTable } from '../components/tables/KeyValueTable';
import type {
  EvaluateModelResponse,
  EvaluationRequest,
  TrainModelRequest,
  TrainModelResponse,
} from '../types/api';
import { formatModelType, formatNumber, formatPercent } from '../utils/formatters';

function buildMetricCards(metrics: Record<string, number | null>) {
  return Object.entries(metrics).map(([key, value]) => (
    <MetricCard
      key={key}
      label={key.toUpperCase()}
      value={value === null ? 'No disponible' : formatNumber(value)}
      tone="default"
    />
  ));
}

export function TrainingPage() {
  const [trainingResult, setTrainingResult] = useState<TrainModelResponse | null>(null);
  const [evaluationResult, setEvaluationResult] = useState<EvaluateModelResponse | null>(null);
  const [trainingLoading, setTrainingLoading] = useState(false);
  const [evaluationLoading, setEvaluationLoading] = useState(false);
  const [trainingMessage, setTrainingMessage] = useState('');
  const [evaluationMessage, setEvaluationMessage] = useState('');
  const [trainingError, setTrainingError] = useState('');
  const [evaluationError, setEvaluationError] = useState('');

  async function handleTrain(payload: TrainModelRequest) {
    setTrainingLoading(true);
    setTrainingError('');
    setTrainingMessage('');

    try {
      const response = await trainModel(payload);
      setTrainingResult(response);
      setTrainingMessage(
        response.reused_existing
          ? 'Se reutilizó un modelo ya entrenado con esa misma configuración.'
          : 'Entrenamiento finalizado correctamente.',
      );
    } catch (error) {
      setTrainingError(
        error instanceof Error ? error.message : 'No fue posible entrenar el modelo.',
      );
    } finally {
      setTrainingLoading(false);
    }
  }

  async function handleEvaluate(payload: EvaluationRequest) {
    setEvaluationLoading(true);
    setEvaluationError('');
    setEvaluationMessage('');

    try {
      const response = await evaluateModel(payload);
      setEvaluationResult(response);
      setEvaluationMessage('Evaluación completada correctamente.');
    } catch (error) {
      setEvaluationError(
        error instanceof Error ? error.message : 'No fue posible evaluar el modelo.',
      );
    } finally {
      setEvaluationLoading(false);
    }
  }

  return (
    <div className="page">
      <section className="page-header">
        <p className="page-header__eyebrow">Entrenamiento y evaluación</p>
        <h2 className="page-header__title">Configura y valida modelos RNN o LSTM</h2>
        <p className="page-header__text">
          Define parámetros básicos de entrenamiento y revisa métricas del modelo
          guardado sin salir del panel.
        </p>
      </section>

      <div className="grid grid--two">
        <InfoCard
          title="Entrenamiento de modelo"
          description="Selecciona el tipo de arquitectura y los parámetros de entrenamiento."
        >
          <TrainingForm onSubmit={handleTrain} loading={trainingLoading} />
          {trainingError ? <AlertMessage tone="error" message={trainingError} /> : null}
          {trainingMessage ? <AlertMessage tone="success" message={trainingMessage} /> : null}
          {trainingLoading ? <LoadingSpinner label="Entrenando modelo..." /> : null}
        </InfoCard>

        <InfoCard
          title="Evaluación del modelo"
          description="Consulta métricas del último artefacto guardado para una configuración."
        >
          <EvaluationForm onSubmit={handleEvaluate} loading={evaluationLoading} />
          {evaluationError ? <AlertMessage tone="error" message={evaluationError} /> : null}
          {evaluationMessage ? <AlertMessage tone="success" message={evaluationMessage} /> : null}
          {evaluationLoading ? <LoadingSpinner label="Evaluando modelo..." /> : null}
        </InfoCard>
      </div>

      {trainingResult ? (
        <InfoCard
          title="Resultado del entrenamiento"
          description="Resumen del modelo entrenado y los artefactos generados."
        >
          <div className="metrics-grid">{buildMetricCards(trainingResult.training_metrics)}</div>
          <KeyValueTable
            rows={[
              {
                label: 'Tipo de modelo entrenado',
                value: formatModelType(trainingResult.model_type),
              },
              {
                label: 'Tamaño de ventana',
                value: String(trainingResult.parameters.window_size),
              },
              {
                label: 'Épocas',
                value: String(trainingResult.parameters.epochs),
              },
              {
                label: 'Tamaño de lote',
                value: String(trainingResult.parameters.batch_size),
              },
              {
                label: 'Proporción de entrenamiento',
                value: formatPercent(Number(trainingResult.parameters.train_split)),
              },
              {
                label: 'Estado',
                value: trainingResult.reused_existing
                  ? 'Modelo reutilizado'
                  : 'Modelo entrenado ahora',
              },
              { label: 'Ruta del modelo guardado', value: trainingResult.model_path },
              { label: 'Ruta del escalador', value: trainingResult.scaler_path },
              { label: 'Ruta de metadatos', value: trainingResult.metadata_path },
            ]}
          />
        </InfoCard>
      ) : null}

      {evaluationResult ? (
        <InfoCard
          title="Resultado de la evaluación"
          description="Métricas devueltas por el backend para el modelo seleccionado."
        >
          <div className="metrics-grid">{buildMetricCards(evaluationResult.metrics)}</div>
          <KeyValueTable
            rows={[
              {
                label: 'Tipo de modelo',
                value: formatModelType(evaluationResult.model_type),
              },
              {
                label: 'Tamaño de ventana',
                value: String(evaluationResult.window_size),
              },
              {
                label: 'Ruta del modelo evaluado',
                value: evaluationResult.model_path,
              },
            ]}
          />
        </InfoCard>
      ) : null}
    </div>
  );
}
