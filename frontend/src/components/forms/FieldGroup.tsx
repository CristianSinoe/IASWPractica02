import type { PropsWithChildren } from 'react';

interface FieldGroupProps extends PropsWithChildren {
  label: string;
  htmlFor: string;
  hint?: string;
}

export function FieldGroup({ label, htmlFor, hint, children }: FieldGroupProps) {
  return (
    <label className="field-group" htmlFor={htmlFor}>
      <span className="field-group__label">{label}</span>
      {children}
      {hint ? <span className="field-group__hint">{hint}</span> : null}
    </label>
  );
}
