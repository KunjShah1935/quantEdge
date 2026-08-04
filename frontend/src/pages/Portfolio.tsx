import React from 'react';
import { PieChart, Pie, Cell, ResponsiveContainer, Legend, Tooltip } from 'recharts';
import { Landmark, Scale, Briefcase, Coins } from 'lucide-react';

const mockHoldings = [
  { ticker: 'AAPL', name: 'Apple Inc.', qty: 1500, cost: 170.20, price: 174.50, weight: 21.0 },
  { ticker: 'NVDA', name: 'NVIDIA Corporation', qty: 400, cost: 820.00, price: 875.20, weight: 28.1 },
  { ticker: 'MSFT', name: 'Microsoft Corporation', qty: 800, cost: 410.50, price: 420.15, weight: 27.0 },
  { ticker: 'TSLA', name: 'Tesla Inc.', qty: 1200, cost: 185.00, price: 171.05, weight: 16.5 },
  { ticker: 'AMD', name: 'Advanced Micro Devices', qty: 500, cost: 160.10, price: 168.20, weight: 6.8 },
];

const COLORS = ['#6366f1', '#10b981', '#3b82f6', '#f59e0b', '#8b5cf6'];

export const Portfolio: React.FC = () => {
  // Calculations
  const holdingsValue = mockHoldings.reduce((sum, h) => sum + (h.qty * h.price), 0);
  const cashReserves = 154820;
  const totalValue = holdingsValue + cashReserves;

  const allocationData = [
    ...mockHoldings.map((h, i) => ({
      name: h.ticker,
      value: Math.round(h.qty * h.price),
      color: COLORS[i % COLORS.length]
    })),
    { name: 'CASH', value: cashReserves, color: '#64748b' }
  ];

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50">Portfolio Allocations</h2>
        <p className="text-xs text-slate-500 dark:text-slate-400">Manage holdings weights, cash reserves, and systematic exposures</p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {/* Net Asset Value */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex justify-between items-start">
            <div>
              <p className="text-xs font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider">Total Net Asset Value</p>
              <h3 className="text-2xl font-bold font-mono mt-1 text-slate-900 dark:text-slate-50">
                ${totalValue.toLocaleString(undefined, { minimumFractionDigits: 2 })}
              </h3>
            </div>
            <div className="p-2 bg-indigo-50 dark:bg-indigo-950/40 rounded text-indigo-600 dark:text-indigo-400">
              <Briefcase className="h-5 w-5" />
            </div>
          </div>
        </div>

        {/* Invested Exposure */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex justify-between items-start">
            <div>
              <p className="text-xs font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider">Securities Exposure</p>
              <h3 className="text-2xl font-bold font-mono mt-1 text-slate-900 dark:text-slate-50">
                ${holdingsValue.toLocaleString(undefined, { minimumFractionDigits: 2 })}
              </h3>
            </div>
            <div className="p-2 bg-emerald-50 dark:bg-emerald-950/40 rounded text-emerald-600 dark:text-emerald-400">
              <Scale className="h-5 w-5" />
            </div>
          </div>
        </div>

        {/* Cash reserves */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex justify-between items-start">
            <div>
              <p className="text-xs font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider">Cash Reserves</p>
              <h3 className="text-2xl font-bold font-mono mt-1 text-slate-900 dark:text-slate-50">
                ${cashReserves.toLocaleString(undefined, { minimumFractionDigits: 2 })}
              </h3>
            </div>
            <div className="p-2 bg-amber-50 dark:bg-amber-950/40 rounded text-amber-600 dark:text-amber-400">
              <Coins className="h-5 w-5" />
            </div>
          </div>
        </div>
      </div>

      {/* Chart and Weights Grid */}
      <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
        {/* Allocation Chart */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded xl:col-span-1 flex flex-col justify-between">
          <div>
            <h4 className="font-bold text-slate-900 dark:text-slate-50 mb-1">Asset Allocation Weight</h4>
            <p className="text-[10px] text-slate-500 dark:text-slate-400">Current allocation across securities and cash</p>
          </div>
          <div className="h-56 w-full flex items-center justify-center mt-4">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={allocationData}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={80}
                  paddingAngle={3}
                  dataKey="value"
                >
                  {allocationData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip 
                  formatter={(value: any) => [`$${Number(value).toLocaleString()}`, 'Value']}
                  contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '4px', color: '#f8fafc', fontFamily: 'monospace', fontSize: '11px' }}
                />
              </PieChart>
            </ResponsiveContainer>
          </div>
          <div className="grid grid-cols-3 gap-2 text-[10px] font-mono mt-4 pt-4 border-t border-slate-100 dark:border-slate-850">
            {allocationData.map((item) => (
              <div key={item.name} className="flex items-center space-x-1.5 justify-center">
                <span className="h-2 w-2 rounded-full" style={{ backgroundColor: item.color }}></span>
                <span className="text-slate-700 dark:text-slate-300 font-semibold">{item.name}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Holdings Table */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded xl:col-span-2">
          <h4 className="font-bold text-slate-900 dark:text-slate-50 mb-4">Securities Holdings Registry</h4>
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse text-xs">
              <thead>
                <tr className="border-b border-slate-200 dark:border-[#222836] text-slate-500 dark:text-slate-400 uppercase tracking-wider font-semibold">
                  <th className="py-2.5 pb-3">Symbol</th>
                  <th className="py-2.5 pb-3">Position Name</th>
                  <th className="py-2.5 pb-3 text-right">Quantity</th>
                  <th className="py-2.5 pb-3 text-right">Avg Cost</th>
                  <th className="py-2.5 pb-3 text-right">Market Price</th>
                  <th className="py-2.5 pb-3 text-right">Market Value</th>
                  <th className="py-2.5 pb-3 text-right">Unrealized PnL</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800/50 font-mono text-slate-800 dark:text-slate-300">
                {mockHoldings.map((hold) => {
                  const marketValue = hold.qty * hold.price;
                  const costBasis = hold.qty * hold.cost;
                  const pnl = marketValue - costBasis;
                  const pnlPct = (pnl / costBasis) * 100;
                  const isPositive = pnl >= 0;
                  
                  return (
                    <tr key={hold.ticker} className="hover:bg-slate-50 dark:hover:bg-slate-800/30">
                      <td className="py-3 font-bold text-slate-900 dark:text-slate-50">{hold.ticker}</td>
                      <td className="py-3 font-sans text-slate-500 dark:text-slate-400">{hold.name}</td>
                      <td className="py-3 text-right">{hold.qty.toLocaleString()}</td>
                      <td className="py-3 text-right">${hold.cost.toFixed(2)}</td>
                      <td className="py-3 text-right font-semibold">${hold.price.toFixed(2)}</td>
                      <td className="py-3 text-right font-semibold">${marketValue.toLocaleString(undefined, { minimumFractionDigits: 2 })}</td>
                      <td className={`py-3 text-right font-bold ${isPositive ? 'text-emerald-600 dark:text-emerald-400' : 'text-rose-600 dark:text-rose-455'}`}>
                        {isPositive ? '+' : ''}${pnl.toLocaleString(undefined, { minimumFractionDigits: 2 })} ({isPositive ? '+' : ''}{pnlPct.toFixed(2)}%)
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};
