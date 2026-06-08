import { useState, type FormEvent } from 'react';

import type { ModelType, PredictionRequest } from '../../types/api';
import { FieldGroup } from './FieldGroup';

interface PredictionFormProps {
  onSubmit: (payload: PredictionRequest) => Promise<void>;
  loading: boolean;
}

const initialState: PredictionRequest = {
  model_type: 'lstm',
  window_size: 24,
  horizon: 12,
};

export function PredictionForm({ onSubmit, loading }: PredictionFormProps) {
  const [form, setForm] = useState<PredictionRequest>(initialState);
  const [validationError, setValidationError] = useState<string>('');

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (form.horizon <= 0 || form.horizon > 168) {
      setValidationError('Las horas a predecir deben estar entre 1 y 168.');
      return;
    }

    setValidationError('');
    await onSubmit(form);
  }

  return (
    <form className="form-grid form-grid--compact" onSubmit={handleSubmit}>
      <FieldGroup label="Tipo de modelo" htmlFor="prediction-model-type">
        <select
          id="prediction-model-type"
          className="input"
          value={form.model_type}
          onChange={(event) =>
            setForm((current) => ({
              ...current,
              model_type: event.target.value as ModelType,
            }))
          }
        >
          <option value="rnn">RNN</option>
          <option value="lstm">LSTM</option>
        </select>
      </FieldGroup>

      <FieldGroup label="Tamaño de ventana" htmlFor="prediction-window-size">
        <select
          id="prediction-window-size"
          className="input"
          value={form.window_size}
          onChange={(event) =>
            setForm((current) => ({
              ...current,
              window_size: Number(event.target.value),
            }))
          }
        >
          <option value={24}>24</option>
          <option value={48}>48</option>
          <option value={72}>72</option>
        </select>
      </FieldGroup>

      <FieldGroup label="Horas a predecir" htmlFor="prediction-horizon">
        <input
          id="prediction-horizon"
          className="input"
          type="number"
          min={1}
          max={168}
          step={1}
          value={form.horizon}
          onChange={(event) =>
            setForm((current) => ({
              ...current,
              horizon: Number(event.target.value),
            }))
          }
        />
      </FieldGroup>

      {validationError ? <p className="form-error">{validationError}</p> : null}

      <div className="form-actions">
        <button className="button" type="submit" disabled={loading}>
          {loading ? 'Generando...' : 'Generar predicción'}
        </button>
      </div>
    </form>
  );
}
