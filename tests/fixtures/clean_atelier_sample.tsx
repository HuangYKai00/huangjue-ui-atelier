import React from "react";

interface OrderItem {
  id: string;
  customerName: string;
  amountFormatted: string;
  statusLabel: string;
}

export function CleanAtelierWorkbench({ orders }: { orders: OrderItem[] }) {
  return (
    <div className="min-h-dvh bg-[var(--bg-canvas)] text-[var(--text-primary)]">
      <header className="flex items-center justify-between border-b border-[var(--border-subtle)] px-6 py-3">
        <div className="flex items-center gap-3">
          <img src="/brand-mark.svg" alt="订单工作台标识" width={24} height={24} />
          <h1 className="text-sm font-semibold">履约对账工作台</h1>
        </div>
        <button
          type="button"
          aria-label="刷新对账列表"
          className="inline-flex h-8 w-8 items-center justify-center rounded-md border border-[var(--border-subtle)] focus-visible:outline-2"
        >
          <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" />
        </button>
      </header>

      <main className="p-6">
        {orders.length === 0 ? (
          <section className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)] p-8">
            <h2 className="text-base font-medium">当前筛选条件下暂无待核销单据</h2>
            <p className="mt-2 text-sm text-[var(--text-secondary)]">
              可导入今日渠道流水文件，或切换筛选时间范围查看历史记录。
            </p>
            <button
              type="button"
              className="mt-4 rounded-md bg-[var(--accent-primary)] px-4 py-2 text-sm font-medium text-[var(--accent-foreground)] transition-transform active:scale-[0.98]"
            >
              导入流水文件
            </button>
          </section>
        ) : (
          <ul className="divide-y divide-[var(--border-subtle)] rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-surface)]">
            {orders.map((item) => (
              <li key={item.id} className="flex items-center justify-between px-4 py-3">
                <span className="text-sm font-medium">{item.customerName}</span>
                <span className="atelier-numeric text-sm text-[var(--text-primary)]">
                  {item.amountFormatted}
                </span>
              </li>
            ))}
          </ul>
        )}
      </main>
    </div>
  );
}
