import { useState, type FormEvent } from 'react';

import type { EvaluationRequest, ModelType } from '../../types/api';
import { FieldGroup } from './FieldGroup';

interface EvaluationFormProps {
  onSubmit: (payload: EvaluationRequest) => Promise<void>;
  loading: boolean;
}

const initialState: EvaluationRequest = {
  model_type: 'lstm',
  window_size: 24,
};

export function EvaluationForm({ onSubmit, loading }: EvaluationFormProps) {
  const [form, setForm] = useState<EvaluationRequest>(initialState);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    await onSubmit(form);
  }

  return (
    <form className="form-grid form-grid--compact" onSubmit={handleSubmit}>
      <FieldGroup label="Tipo de modelo" htmlFor="evaluation-model-type">
        <select
          id="evaluation-model-type"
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

      <FieldGroup label="Tamaño de ventana" htmlFor="evaluation-window-size">
        <select
          id="evaluation-window-size"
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

      <div className="form-actions">
        <button className="button button--secondary" type="submit" disabled={loading}>
          {loading ? 'Evaluando...' : 'Evaluar modelo'}
        </button>
      </div>
    </form>
  );
}
