import type { PropsWithChildren, ReactNode } from 'react';

interface AppShellProps extends PropsWithChildren {
  navigation: ReactNode;
}

export function AppShell({ children, navigation }: AppShellProps) {
  return (
    <div className="app-shell">
      <aside className="app-sidebar">
        <div>
          <p className="app-sidebar__eyebrow">Sistema académico</p>
          <h1 className="app-sidebar__title">Pronóstico de consumo energético</h1>
          <p className="app-sidebar__description">
            Interfaz para monitorear el backend, entrenar modelos secuenciales y
            consultar predicciones futuras de demanda energética.
          </p>
        </div>

        <nav className="app-nav">{navigation}</nav>
      </aside>

      <main className="app-content">{children}</main>
    </div>
  );
}
