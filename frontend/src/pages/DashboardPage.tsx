import { useEffect, useState } from 'react';

import { getDatasetSummary, getHealthStatus } from '../api/energyApi';
import { InfoCard } from '../components/cards/InfoCard';
import { MetricCard } from '../components/cards/MetricCard';
import { StatusCard } from '../components/cards/StatusCard';
import { AlertMessage } from '../components/feedback/AlertMessage';
import { LoadingSpinner } from '../components/feedback/LoadingSpinner';
import { KeyValueTable } from '../components/tables/KeyValueTable';
import { SampleDataTable } from '../components/tables/SampleDataTable';
import type { DatasetSummaryResponse, HealthResponse } from '../types/api';
import { formatDateTime, formatNumber } from '../utils/formatters';

export function DashboardPage() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [dataset, setDataset] = useState<DatasetSummaryResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    async function loadDashboardData() {
      setLoading(true);
      setError('');

      try {
        const [healthResponse, datasetResponse] = await Promise.all([
          getHealthStatus(),
          getDatasetSummary(),
        ]);

        setHealth(healthResponse);
        setDataset(datasetResponse);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'No fue posible cargar el panel.');
      } finally {
        setLoading(false);
      }
    }

    void loadDashboardData();
  }, []);

  const nullValuesRows = dataset
    ? Object.entries(dataset.null_values).map(([column, value]) => ({
        label: column,
        value: formatNumber(value, 0),
      }))
    : [];

  return (
    <div className="page">
      <section className="hero">
        <div>
          <p className="hero__eyebrow">Panel principal</p>
          <h2 className="hero__title">Seguimiento del sistema de pronóstico energético</h2>
          <p className="hero__text">
            Esta interfaz permite revisar la disponibilidad del backend, validar el
            conjunto de datos y preparar el flujo para entrenamiento, evaluación y
            predicción con modelos recurrentes.
          </p>
        </div>
      </section>

      {error ? <AlertMessage tone="error" message={error} /> : null}

      {loading ? <LoadingSpinner label="Consultando estado del sistema y dataset..." /> : null}

      <div className="grid grid--two">
        <InfoCard title="Estado del backend">
          <StatusCard
            label={health?.app_name ?? 'Servicio principal'}
            status={health?.status === 'ok' ? 'connected' : 'offline'}
            detail={
              health
                ? `Versión ${health.version}. El backend respondió correctamente.`
                : 'No se recibió respuesta del servicio.'
            }
          />
        </InfoCard>

        <InfoCard title="Resumen rápido del dataset">
          <div className="metrics-grid">
            <MetricCard
              label="Archivo"
              value={dataset?.file_name ?? 'Sin datos'}
              tone="default"
            />
            <MetricCard
              label="Registros"
              value={dataset ? formatNumber(dataset.rows, 0) : 'Sin datos'}
              tone="default"
            />
            <MetricCard
              label="Columnas"
              value={dataset ? formatNumber(dataset.columns.length, 0) : 'Sin datos'}
              tone="default"
            />
          </div>
        </InfoCard>
      </div>

      {dataset ? (
        <>
          <div className="grid grid--two">
            <InfoCard
              title="Detalle del dataset"
              description="Vista resumida de los datos históricos detectados por el backend."
            >
              <KeyValueTable
                rows={[
                  { label: 'Nombre del archivo', value: dataset.file_name },
                  { label: 'Número de registros', value: formatNumber(dataset.rows, 0) },
                  { label: 'Columnas detectadas', value: dataset.columns.join(', ') },
                  { label: 'Fecha mínima', value: formatDateTime(dataset.min_datetime) },
                  { label: 'Fecha máxima', value: formatDateTime(dataset.max_datetime) },
                ]}
              />
            </InfoCard>

            <InfoCard
              title="Valores nulos"
              description="Cantidad de valores faltantes por columna."
            >
              <KeyValueTable rows={nullValuesRows} />
            </InfoCard>
          </div>

          <InfoCard
            title="Datos históricos"
            description="Muestra inicial enviada por el backend para validar el formato."
          >
            <SampleDataTable rows={dataset.sample_rows} />
          </InfoCard>
        </>
      ) : null}
    </div>
  );
}
