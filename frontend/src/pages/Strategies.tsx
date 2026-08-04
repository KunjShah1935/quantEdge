import React, { useState } from 'react';
import { Play, Square, Settings, Cpu, Shield, HelpCircle } from 'lucide-react';

const initialStrategies = [
  { id: 'strat-01', name: 'MACD Momentum Trend Follower', type: 'Trend Following', status: 'RUNNING', return: 24.50, winRate: 64.2, profitFactor: 1.65, allocations: '$250,000', security: 'AAPL, NVDA' },
  { id: 'strat-02', name: 'Bollinger Band Mean Reversion', type: 'Mean Reversion', status: 'RUNNING', return: 12.80, winRate: 72.8, profitFactor: 1.45, allocations: '$400,000', security: 'QQQ' },
  { id: 'strat-03', name: 'Intraday Grid Arbitrage', type: 'Grid Trading', status: 'PAUSED', return: -2.15, winRate: 48.0, profitFactor: 0.94, allocations: '$100,000', security: 'TSLA' },
  { id: 'strat-04', name: 'Statistical Cointegration Spread', type: 'Arbitrage', status: 'IDLE', return: 38.40, winRate: 81.5, profitFactor: 2.10, allocations: '$500,000', security: 'SPY / QQQ' },
];

export const Strategies: React.FC = () => {
  const [strategies, setStrategies] = useState(initialStrategies);

  const toggleStatus = (id: string) => {
    setStrategies(prev => prev.map(strat => {
      if (strat.id !== id) return strat;
      
      let nextStatus = 'RUNNING';
      if (strat.status === 'RUNNING') {
        nextStatus = 'PAUSED';
      } else if (strat.status === 'PAUSED') {
        nextStatus = 'RUNNING';
      } else {
        nextStatus = 'RUNNING';
      }
      
      return { ...strat, status: nextStatus };
    }));
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50">Strategy Registry</h2>
        <p className="text-xs text-slate-500 dark:text-slate-400">Deploy, manage, and monitor automated trading algorithms</p>
      </div>

      {/* Grid List */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {strategies.map((strat) => {
          const isRunning = strat.status === 'RUNNING';
          const isPositive = strat.return >= 0;
          
          return (
            <div 
              key={strat.id} 
              className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] rounded p-5 flex flex-col justify-between"
            >
              {/* Card Title & Type */}
              <div>
                <div className="flex justify-between items-start">
                  <div>
                    <h3 className="font-bold text-slate-900 dark:text-slate-50 text-sm">{strat.name}</h3>
                    <p className="text-[10px] uppercase font-bold tracking-wider text-slate-400 dark:text-slate-500 mt-0.5">{strat.type}</p>
                  </div>
                  <span className={`inline-flex items-center px-2 py-0.5 rounded text-[10px] font-bold ${
                    strat.status === 'RUNNING' 
                      ? 'bg-emerald-50 dark:bg-emerald-950/20 text-emerald-700 dark:text-emerald-400 border border-emerald-200 dark:border-emerald-900/30' 
                      : strat.status === 'PAUSED'
                      ? 'bg-amber-50 dark:bg-amber-950/20 text-amber-700 dark:text-amber-400 border border-amber-200 dark:border-amber-900/30'
                      : 'bg-slate-100 dark:bg-slate-800 text-slate-500 dark:text-slate-400 border border-slate-200 dark:border-slate-700'
                  }`}>
                    {strat.status}
                  </span>
                </div>

                {/* Sub Metadata */}
                <div className="mt-4 grid grid-cols-3 gap-2 border-t border-b border-slate-100 dark:border-slate-850 py-3 my-3">
                  <div className="text-center md:text-left">
                    <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Total Return</span>
                    <span className={`text-sm font-bold font-mono ${isPositive ? 'text-emerald-600 dark:text-emerald-400' : 'text-rose-600 dark:text-rose-400'}`}>
                      {isPositive ? '+' : ''}{strat.return.toFixed(2)}%
                    </span>
                  </div>
                  <div className="text-center md:text-left">
                    <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Win Rate</span>
                    <span className="text-sm font-bold font-mono text-slate-900 dark:text-slate-100">{strat.winRate}%</span>
                  </div>
                  <div className="text-center md:text-left">
                    <span className="text-[10px] text-slate-400 dark:text-slate-500 block uppercase tracking-wider">Profit Factor</span>
                    <span className="text-sm font-bold font-mono text-slate-900 dark:text-slate-100">{strat.profitFactor}</span>
                  </div>
                </div>

                {/* Target Allocations / Assets */}
                <div className="space-y-1 text-xs mb-6">
                  <div className="flex justify-between">
                    <span className="text-slate-400 dark:text-slate-500">Allocated capital:</span>
                    <span className="font-mono font-semibold text-slate-800 dark:text-slate-200">{strat.allocations}</span>
                  </div>
                  <div className="flex justify-between">
                    <span className="text-slate-400 dark:text-slate-500">Target assets:</span>
                    <span className="font-mono font-semibold text-slate-800 dark:text-slate-200">{strat.security}</span>
                  </div>
                </div>
              </div>

              {/* Bot Control Panel Operations */}
              <div className="flex items-center justify-between border-t border-slate-100 dark:border-slate-850 pt-3">
                <div className="flex items-center space-x-2 text-[10px] font-mono text-slate-400 dark:text-slate-500">
                  <Cpu className="h-3.5 w-3.5" /> ID: {strat.id}
                </div>
                <div className="flex space-x-2">
                  <button 
                    onClick={() => toggleStatus(strat.id)}
                    className={`flex items-center px-3 py-1.5 rounded text-xs font-semibold border cursor-pointer duration-150 ${
                      isRunning 
                        ? 'bg-rose-50 hover:bg-rose-100 dark:bg-rose-950/20 dark:hover:bg-rose-900/30 border-rose-200 dark:border-rose-900/30 text-rose-700 dark:text-rose-450' 
                        : 'bg-emerald-50 hover:bg-emerald-100 dark:bg-emerald-950/20 dark:hover:bg-emerald-900/30 border-emerald-200 dark:border-emerald-900/30 text-emerald-700 dark:text-emerald-450'
                    }`}
                  >
                    {isRunning ? (
                      <>
                        <Square className="h-3 w-3 mr-1.5 fill-current" /> Stop Bot
                      </>
                    ) : (
                      <>
                        <Play className="h-3 w-3 mr-1.5 fill-current" /> Start Bot
                      </>
                    )}
                  </button>
                  <button className="flex items-center justify-center p-1.5 bg-slate-50 hover:bg-slate-100 dark:bg-slate-800 dark:hover:bg-slate-700 border border-slate-200 dark:border-slate-700 rounded text-slate-500 dark:text-slate-400 cursor-pointer">
                    <Settings className="h-3.5 w-3.5" />
                  </button>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Safety Shield Info Card */}
      <div className="bg-slate-100 dark:bg-slate-900 border border-slate-200 dark:border-slate-800 p-4 rounded flex items-start">
        <Shield className="h-5 w-5 text-indigo-500 dark:text-indigo-400 shrink-0 mt-0.5" />
        <div className="ml-3 text-xs">
          <h4 className="font-semibold text-slate-800 dark:text-slate-200">Execution Safety Guidelines</h4>
          <p className="text-slate-500 dark:text-slate-450 mt-1">
            Running strategies automatically dispatch transactions to virtual or live execution brokers. Ensure database configurations, 
            risk ceilings, and exposure matrices are adjusted inside configuration panels before starting live execution.
          </p>
        </div>
      </div>
    </div>
  );
};
