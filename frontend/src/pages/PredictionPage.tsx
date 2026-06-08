import { useMemo, useState } from 'react';

import { generatePrediction } from '../api/energyApi';
import { InfoCard } from '../components/cards/InfoCard';
import { MetricCard } from '../components/cards/MetricCard';
import { PredictionChart } from '../components/charts/PredictionChart';
import { AlertMessage } from '../components/feedback/AlertMessage';
import { LoadingSpinner } from '../components/feedback/LoadingSpinner';
import { PredictionForm } from '../components/forms/PredictionForm';
import { PredictionTable } from '../components/tables/PredictionTable';
import type { PredictionRequest, PredictionResponse } from '../types/api';
import { buildPredictionRows, formatModelType, formatNumber } from '../utils/formatters';

export function PredictionPage() {
  const [prediction, setPrediction] = useState<PredictionResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');

  async function handlePredict(payload: PredictionRequest) {
    setLoading(true);
    setError('');
    setMessage('');

    try {
      const response = await generatePrediction(payload);
      setPrediction(response);
      setMessage('Predicción generada correctamente.');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'No fue posible generar la predicción.');
    } finally {
      setLoading(false);
    }
  }

  const predictionRows = useMemo(
    () => (prediction ? buildPredictionRows(prediction) : []),
    [prediction],
  );

  return (
    <div className="page">
      <section className="page-header">
        <p className="page-header__eyebrow">Predicción de consumo</p>
        <h2 className="page-header__title">Genera horizontes futuros de consumo energético</h2>
        <p className="page-header__text">
          Selecciona un modelo previamente entrenado y consulta una proyección horaria
          en tabla y gráfica.
        </p>
      </section>

      <InfoCard
        title="Generar predicción"
        description="El backend utilizará el último modelo disponible para la configuración seleccionada."
      >
        <PredictionForm onSubmit={handlePredict} loading={loading} />
        {error ? <AlertMessage tone="error" message={error} /> : null}
        {message ? <AlertMessage tone="success" message={message} /> : null}
        {loading ? <LoadingSpinner label="Calculando predicción..." /> : null}
      </InfoCard>

      {prediction ? (
        <>
          <InfoCard title="Resumen de la predicción" description="Datos principales del resultado.">
            <div className="metrics-grid">
              <MetricCard
                label="Modelo usado"
                value={formatModelType(prediction.model_type)}
                tone="default"
              />
              <MetricCard
                label="Tamaño de ventana"
                value={String(prediction.window_size)}
                tone="default"
              />
              <MetricCard
                label="Horas proyectadas"
                value={String(prediction.horizon)}
                tone="default"
              />
              <MetricCard
                label="Unidad"
                value={prediction.unit}
                tone="default"
              />
            </div>
          </InfoCard>

          <div className="grid grid--two">
            <InfoCard title="Predicción futura" description="Visualización del consumo predicho.">
              <PredictionChart data={predictionRows} unit={prediction.unit} />
            </InfoCard>

            <InfoCard
              title="Consumo estimado"
              description={`Se generaron ${formatNumber(prediction.predicted_values.length, 0)} valores futuros.`}
            >
              <PredictionTable rows={predictionRows} unit={prediction.unit} />
            </InfoCard>
          </div>
        </>
      ) : null}
    </div>
  );
}
