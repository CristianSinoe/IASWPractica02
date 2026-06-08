import type { PropsWithChildren, ReactNode } from 'react';

interface InfoCardProps extends PropsWithChildren {
  title: string;
  description?: string;
  action?: ReactNode;
}

export function InfoCard({ title, description, action, children }: InfoCardProps) {
  return (
    <section className="card">
      <header className="card__header">
        <div>
          <h2 className="card__title">{title}</h2>
          {description ? <p className="card__description">{description}</p> : null}
        </div>
        {action ? <div>{action}</div> : null}
      </header>
      <div>{children}</div>
    </section>
  );
}
