import { useState, type FormEvent } from 'react';

import type { ModelType, TrainModelRequest } from '../../types/api';
import { FieldGroup } from './FieldGroup';

interface TrainingFormProps {
  onSubmit: (payload: TrainModelRequest) => Promise<void>;
  loading: boolean;
}

const initialState: TrainModelRequest = {
  model_type: 'lstm',
  window_size: 24,
  epochs: 10,
  batch_size: 32,
  train_split: 0.8,
};

export function TrainingForm({ onSubmit, loading }: TrainingFormProps) {
  const [form, setForm] = useState<TrainModelRequest>(initialState);
  const [validationError, setValidationError] = useState<string>('');

  function updateField<K extends keyof TrainModelRequest>(field: K, value: TrainModelRequest[K]) {
    setForm((current) => ({ ...current, [field]: value }));
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (form.epochs <= 0 || form.batch_size <= 0) {
      setValidationError('Épocas y tamaño de lote deben ser mayores a cero.');
      return;
    }

    if (form.train_split <= 0 || form.train_split >= 1) {
      setValidationError('La proporción de entrenamiento debe estar entre 0 y 1.');
      return;
    }

    setValidationError('');
    await onSubmit(form);
  }

  return (
    <form className="form-grid" onSubmit={handleSubmit}>
      <FieldGroup label="Tipo de modelo" htmlFor="training-model-type">
        <select
          id="training-model-type"
          className="input"
          value={form.model_type}
          onChange={(event) => updateField('model_type', event.target.value as ModelType)}
        >
          <option value="rnn">RNN</option>
          <option value="lstm">LSTM</option>
        </select>
      </FieldGroup>

      <FieldGroup label="Tamaño de ventana" htmlFor="training-window-size">
        <select
          id="training-window-size"
          className="input"
          value={form.window_size}
          onChange={(event) => updateField('window_size', Number(event.target.value))}
        >
          <option value={24}>24</option>
          <option value={48}>48</option>
          <option value={72}>72</option>
        </select>
      </FieldGroup>

      <FieldGroup label="Épocas" htmlFor="training-epochs">
        <input
          id="training-epochs"
          className="input"
          type="number"
          min={1}
          value={form.epochs}
          onChange={(event) => updateField('epochs', Number(event.target.value))}
        />
      </FieldGroup>

      <FieldGroup label="Tamaño de lote" htmlFor="training-batch-size">
        <input
          id="training-batch-size"
          className="input"
          type="number"
          min={1}
          value={form.batch_size}
          onChange={(event) => updateField('batch_size', Number(event.target.value))}
        />
      </FieldGroup>

      <FieldGroup
        label="Proporción de entrenamiento"
        htmlFor="training-train-split"
        hint="Usa valores entre 0.1 y 0.95"
      >
        <input
          id="training-train-split"
          className="input"
          type="number"
          min={0.1}
          max={0.95}
          step={0.05}
          value={form.train_split}
          onChange={(event) => updateField('train_split', Number(event.target.value))}
        />
      </FieldGroup>

      {validationError ? <p className="form-error">{validationError}</p> : null}

      <div className="form-actions">
        <button className="button" type="submit" disabled={loading}>
          {loading ? 'Entrenando...' : 'Entrenar modelo'}
        </button>
      </div>
    </form>
  );
}
