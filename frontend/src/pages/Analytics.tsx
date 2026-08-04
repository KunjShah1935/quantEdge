import React from 'react';
import { Percent, TrendingUp, ShieldAlert, BarChart3, HelpCircle } from 'lucide-react';

export const Analytics: React.FC = () => {
  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50">Analytics & Risk Metrics</h2>
        <p className="text-xs text-slate-500 dark:text-slate-400">Institutional performance metrics, risk ratios, and capital metrics</p>
      </div>

      {/* Main Stats Categorized */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Performance Ratios */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex items-center space-x-2 mb-4 border-b border-slate-100 dark:border-slate-850 pb-2">
            <TrendingUp className="h-4 w-4 text-emerald-500" />
            <h3 className="font-bold text-slate-950 dark:text-slate-50 text-sm">Performance Ratios</h3>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="bg-slate-50 dark:bg-[#0c0f16] border border-slate-100 dark:border-slate-850/50 p-3 rounded">
              <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Sharpe Ratio</span>
              <span className="text-lg font-bold font-mono text-slate-950 dark:text-slate-100">2.24</span>
              <span className="text-[9px] text-slate-400 dark:text-slate-500 block mt-1">Annualized risk-adjusted return</span>
            </div>
            <div className="bg-slate-50 dark:bg-[#0c0f16] border border-slate-100 dark:border-slate-850/50 p-3 rounded">
              <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Sortino Ratio</span>
              <span className="text-lg font-bold font-mono text-slate-950 dark:text-slate-100">2.84</span>
              <span className="text-[9px] text-slate-400 dark:text-slate-500 block mt-1">Downside deviation adjustment</span>
            </div>
            <div className="bg-slate-50 dark:bg-[#0c0f16] border border-slate-100 dark:border-slate-850/50 p-3 rounded">
              <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Treynor Ratio</span>
              <span className="text-lg font-bold font-mono text-slate-950 dark:text-slate-100">0.18</span>
              <span className="text-[9px] text-slate-400 dark:text-slate-500 block mt-1">Systematic risk adjustment</span>
            </div>
            <div className="bg-slate-50 dark:bg-[#0c0f16] border border-slate-100 dark:border-slate-850/50 p-3 rounded">
              <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Information Ratio</span>
              <span className="text-lg font-bold font-mono text-slate-950 dark:text-slate-100">1.15</span>
              <span className="text-[9px] text-slate-400 dark:text-slate-500 block mt-1">Active excess benchmark return</span>
            </div>
          </div>
        </div>

        {/* Risk & Exposure Telemetry */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex items-center space-x-2 mb-4 border-b border-slate-100 dark:border-slate-850 pb-2">
            <ShieldAlert className="h-4 w-4 text-rose-500" />
            <h3 className="font-bold text-slate-950 dark:text-slate-50 text-sm">Risk Profile & Exposure</h3>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div className="bg-slate-50 dark:bg-[#0c0f16] border border-slate-100 dark:border-slate-850/50 p-3 rounded">
              <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Max Peak Drawdown</span>
              <span className="text-lg font-bold font-mono text-rose-600 dark:text-rose-400">-8.42%</span>
              <span className="text-[9px] text-slate-400 dark:text-slate-500 block mt-1">Maximum historical trough</span>
            </div>
            <div className="bg-slate-50 dark:bg-[#0c0f16] border border-slate-100 dark:border-slate-850/50 p-3 rounded">
              <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Value at Risk (95% VaR)</span>
              <span className="text-lg font-bold font-mono text-slate-950 dark:text-slate-100">-2.10%</span>
              <span className="text-[9px] text-slate-400 dark:text-slate-500 block mt-1">Daily maximum potential loss</span>
            </div>
            <div className="bg-slate-50 dark:bg-[#0c0f16] border border-slate-100 dark:border-slate-850/50 p-3 rounded">
              <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Portfolio Beta</span>
              <span className="text-lg font-bold font-mono text-slate-950 dark:text-slate-100">0.85</span>
              <span className="text-[9px] text-slate-400 dark:text-slate-500 block mt-1">S&P 500 benchmark volatility</span>
            </div>
            <div className="bg-slate-50 dark:bg-[#0c0f16] border border-slate-100 dark:border-slate-850/50 p-3 rounded">
              <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Systematic Alpha</span>
              <span className="text-lg font-bold font-mono text-emerald-600 dark:text-emerald-400">+4.20%</span>
              <span className="text-[9px] text-slate-400 dark:text-slate-500 block mt-1">Outperformance above beta</span>
            </div>
          </div>
        </div>

        {/* Return Performance Details */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex items-center space-x-2 mb-4 border-b border-slate-100 dark:border-slate-850 pb-2">
            <Percent className="h-4 w-4 text-indigo-500" />
            <h3 className="font-bold text-slate-950 dark:text-slate-50 text-sm">Return Metrics</h3>
          </div>

          <div className="space-y-3 text-xs">
            <div className="flex justify-between border-b border-slate-100 dark:border-slate-850/50 pb-2">
              <span className="text-slate-400 dark:text-slate-500">CAGR (Compound Annual Growth):</span>
              <span className="font-mono font-bold text-slate-950 dark:text-slate-100">22.40%</span>
            </div>
            <div className="flex justify-between border-b border-slate-100 dark:border-slate-850/50 pb-2">
              <span className="text-slate-400 dark:text-slate-500">Annualized Standard Deviation:</span>
              <span className="font-mono font-bold text-slate-950 dark:text-slate-100">10.05%</span>
            </div>
            <div className="flex justify-between border-b border-slate-100 dark:border-slate-850/50 pb-2">
              <span className="text-slate-400 dark:text-slate-500">Total Net Profit:</span>
              <span className="font-mono font-bold text-emerald-605 dark:text-emerald-400">+$245,680.00</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400 dark:text-slate-500">Profit Factor:</span>
              <span className="font-mono font-bold text-slate-950 dark:text-slate-100">1.84</span>
            </div>
          </div>
        </div>

        {/* Trade Statistics */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex items-center space-x-2 mb-4 border-b border-slate-100 dark:border-slate-850 pb-2">
            <BarChart3 className="h-4 w-4 text-indigo-500" />
            <h3 className="font-bold text-slate-950 dark:text-slate-50 text-sm">Execution Statistics</h3>
          </div>

          <div className="space-y-3 text-xs">
            <div className="flex justify-between border-b border-slate-100 dark:border-slate-850/50 pb-2">
              <span className="text-slate-400 dark:text-slate-500">Total Executed Trades:</span>
              <span className="font-mono font-bold text-slate-950 dark:text-slate-100">1,250</span>
            </div>
            <div className="flex justify-between border-b border-slate-100 dark:border-slate-850/50 pb-2">
              <span className="text-slate-400 dark:text-slate-500">Average Win Amount:</span>
              <span className="font-mono font-bold text-emerald-600 dark:text-emerald-400">+$420.00</span>
            </div>
            <div className="flex justify-between border-b border-slate-100 dark:border-slate-850/50 pb-2">
              <span className="text-slate-400 dark:text-slate-500">Average Loss Amount:</span>
              <span className="font-mono font-bold text-rose-600 dark:text-rose-455">-$280.00</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-400 dark:text-slate-500">Average Trade Duration:</span>
              <span className="font-mono font-bold text-slate-950 dark:text-slate-100">42 Minutes</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
