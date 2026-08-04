import React, { useState } from 'react';
import { Play, Calendar, DollarSign, Database, Sliders, CheckCircle, RefreshCw } from 'lucide-react';

const mockHistoricRuns = [
  { id: 'bt-903', strategy: 'Statistical Cointegration Spread', ticker: 'SPY/QQQ', start: '2023-01-01', end: '2023-12-31', return: 28.40, sharpe: 2.10, drawdown: 6.20, status: 'COMPLETED' },
  { id: 'bt-902', strategy: 'MACD Momentum Trend Follower', ticker: 'AAPL', start: '2022-01-01', end: '2022-12-31', return: -1.80, sharpe: -0.15, drawdown: 24.10, status: 'COMPLETED' },
  { id: 'bt-901', strategy: 'Bollinger Band Mean Reversion', ticker: 'QQQ', start: '2023-06-01', end: '2023-12-31', return: 14.50, sharpe: 1.45, drawdown: 8.20, status: 'COMPLETED' },
  { id: 'bt-900', strategy: 'Intraday Grid Arbitrage', ticker: 'TSLA', start: '2023-10-01', end: '2023-11-30', return: 3.20, sharpe: 0.88, drawdown: 4.50, status: 'COMPLETED' },
];

export const Backtests: React.FC = () => {
  const [strategy, setStrategy] = useState('strat-01');
  const [ticker, setTicker] = useState('AAPL');
  const [start, setStart] = useState('2023-01-01');
  const [end, setEnd] = useState('2023-12-31');
  const [capital, setCapital] = useState('100000');
  const [resolution, setResolution] = useState('1d');

  const [runs, setRuns] = useState(mockHistoricRuns);
  const [isRunning, setIsRunning] = useState(false);

  const triggerBacktest = (e: React.FormEvent) => {
    e.preventDefault();
    setIsRunning(true);
    
    setTimeout(() => {
      setIsRunning(false);
      const randomReturn = (Math.random() * 40 - 15); // -15% to +25%
      const randomSharpe = Number((Math.random() * 2 + 0.1).toFixed(2));
      const randomDrawdown = Number((Math.random() * 18 + 2).toFixed(2));
      
      const newRun = {
        id: `bt-${Math.floor(Math.random() * 900 + 100)}`,
        strategy: strategy === 'strat-01' ? 'MACD Momentum Trend Follower' : 
                  strategy === 'strat-02' ? 'Bollinger Band Mean Reversion' : 
                  strategy === 'strat-03' ? 'Intraday Grid Arbitrage' : 'Statistical Cointegration Spread',
        ticker,
        start,
        end,
        return: Number(randomReturn.toFixed(2)),
        sharpe: randomSharpe,
        drawdown: randomDrawdown,
        status: 'COMPLETED'
      };
      
      setRuns(prev => [newRun, ...prev]);
    }, 2000);
  };

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h2 className="text-xl font-bold text-slate-900 dark:text-slate-50">Backtesting Engine</h2>
        <p className="text-xs text-slate-500 dark:text-slate-400">Reconstruct historical performance with institutional point-in-time ticks</p>
      </div>

      <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
        {/* Parameters Panel */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded xl:col-span-1">
          <div className="flex items-center space-x-2 mb-4 border-b border-slate-100 dark:border-slate-850 pb-2">
            <Sliders className="h-4 w-4 text-indigo-500" />
            <h3 className="font-bold text-slate-950 dark:text-slate-50 text-sm">Simulation Parameters</h3>
          </div>

          <form onSubmit={triggerBacktest} className="space-y-4 text-xs">
            {/* Select Strategy */}
            <div className="space-y-1.5">
              <label className="text-slate-500 dark:text-slate-400 font-semibold block">Strategy Script</label>
              <select 
                value={strategy}
                onChange={(e) => setStrategy(e.target.value)}
                className="w-full px-3 py-2 bg-slate-50 dark:bg-[#0c0f16] border border-slate-200 dark:border-[#222836] text-slate-900 dark:text-slate-100 rounded focus:outline-hidden focus:border-indigo-500 font-sans cursor-pointer"
              >
                <option value="strat-01">MACD Momentum Trend Follower</option>
                <option value="strat-02">Bollinger Band Mean Reversion</option>
                <option value="strat-03">Intraday Grid Arbitrage</option>
                <option value="strat-04">Statistical Cointegration Spread</option>
              </select>
            </div>

            {/* Security ticker */}
            <div className="space-y-1.5">
              <label className="text-slate-500 dark:text-slate-400 font-semibold block">Security Ticker</label>
              <input 
                type="text" 
                value={ticker}
                onChange={(e) => setTicker(e.target.value.toUpperCase())}
                className="w-full px-3 py-2 bg-slate-50 dark:bg-[#0c0f16] border border-slate-200 dark:border-[#222836] text-slate-900 dark:text-slate-100 rounded focus:outline-hidden focus:border-indigo-500 font-mono"
              />
            </div>

            {/* Date ranges */}
            <div className="grid grid-cols-2 gap-2">
              <div className="space-y-1.5">
                <label className="text-slate-500 dark:text-slate-400 font-semibold block flex items-center">
                  <Calendar className="h-3.5 w-3.5 mr-1" /> Start Date
                </label>
                <input 
                  type="date" 
                  value={start}
                  onChange={(e) => setStart(e.target.value)}
                  className="w-full px-3 py-1.5 bg-slate-50 dark:bg-[#0c0f16] border border-slate-200 dark:border-[#222836] text-slate-900 dark:text-slate-100 rounded focus:outline-hidden focus:border-indigo-500 font-sans cursor-pointer"
                />
              </div>
              <div className="space-y-1.5">
                <label className="text-slate-500 dark:text-slate-400 font-semibold block flex items-center">
                  <Calendar className="h-3.5 w-3.5 mr-1" /> End Date
                </label>
                <input 
                  type="date" 
                  value={end}
                  onChange={(e) => setEnd(e.target.value)}
                  className="w-full px-3 py-1.5 bg-slate-50 dark:bg-[#0c0f16] border border-slate-200 dark:border-[#222836] text-slate-900 dark:text-slate-100 rounded focus:outline-hidden focus:border-indigo-500 font-sans cursor-pointer"
                />
              </div>
            </div>

            {/* Initial capital */}
            <div className="space-y-1.5">
              <label className="text-slate-500 dark:text-slate-400 font-semibold block flex items-center">
                <DollarSign className="h-3.5 w-3.5 mr-0.5" /> Initial Capital
              </label>
              <input 
                type="number" 
                value={capital}
                onChange={(e) => setCapital(e.target.value)}
                className="w-full px-3 py-2 bg-slate-50 dark:bg-[#0c0f16] border border-slate-200 dark:border-[#222836] text-slate-900 dark:text-slate-100 rounded focus:outline-hidden focus:border-indigo-500 font-mono"
              />
            </div>

            {/* Tick Resolution */}
            <div className="space-y-1.5">
              <label className="text-slate-500 dark:text-slate-400 font-semibold block flex items-center">
                <Database className="h-3.5 w-3.5 mr-1" /> Resolution
              </label>
              <select 
                value={resolution}
                onChange={(e) => setResolution(e.target.value)}
                className="w-full px-3 py-2 bg-slate-50 dark:bg-[#0c0f16] border border-slate-200 dark:border-[#222836] text-slate-900 dark:text-slate-100 rounded focus:outline-hidden focus:border-indigo-500 font-sans cursor-pointer"
              >
                <option value="1m">1 Minute Ticks</option>
                <option value="5m">5 Minute Ticks</option>
                <option value="1h">1 Hour Candles</option>
                <option value="1d">Daily Close</option>
              </select>
            </div>

            {/* Submit Button */}
            <button 
              type="submit" 
              disabled={isRunning}
              className="w-full flex items-center justify-center py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white font-bold rounded cursor-pointer duration-150 disabled:opacity-50"
            >
              {isRunning ? (
                <>
                  <RefreshCw className="h-4 w-4 mr-2 animate-spin" /> RUNNING HISTORY...
                </>
              ) : (
                <>
                  <Play className="h-4 w-4 mr-2 fill-current" /> RUN BACKTEST
                </>
              )}
            </button>
          </form>
        </div>

        {/* History Table */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded xl:col-span-2">
          <div className="flex justify-between items-center mb-4 pb-2 border-b border-slate-100 dark:border-slate-850">
            <h3 className="font-bold text-slate-950 dark:text-slate-50 text-sm">Simulation History</h3>
            <span className="text-[10px] text-slate-500 dark:text-slate-400 uppercase tracking-wider font-semibold font-mono">
              Total Runs: {runs.length}
            </span>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse text-xs">
              <thead>
                <tr className="border-b border-slate-200 dark:border-[#222836] text-slate-500 dark:text-slate-400 uppercase tracking-wider font-semibold">
                  <th className="py-2.5 pb-3">Run ID</th>
                  <th className="py-2.5 pb-3">Strategy</th>
                  <th className="py-2.5 pb-3">Asset</th>
                  <th className="py-2.5 pb-3 text-right">Return</th>
                  <th className="py-2.5 pb-3 text-right">Sharpe</th>
                  <th className="py-2.5 pb-3 text-right">Drawdown</th>
                  <th className="py-2.5 pb-3 text-center">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 dark:divide-slate-800/50 font-mono text-slate-800 dark:text-slate-300">
                {runs.map((run) => {
                  const isPositive = run.return >= 0;
                  return (
                    <tr key={run.id} className="hover:bg-slate-50 dark:hover:bg-slate-800/30">
                      <td className="py-3 text-slate-500 dark:text-slate-400">{run.id}</td>
                      <td className="py-3 font-sans font-semibold text-slate-900 dark:text-slate-100">{run.strategy}</td>
                      <td className="py-3 font-bold text-slate-900 dark:text-slate-50">{run.ticker}</td>
                      <td className={`py-3 text-right font-bold ${isPositive ? 'text-emerald-600 dark:text-emerald-400' : 'text-rose-600 dark:text-rose-400'}`}>
                        {isPositive ? '+' : ''}{run.return.toFixed(2)}%
                      </td>
                      <td className="py-3 text-right font-bold text-slate-900 dark:text-slate-100">{run.sharpe.toFixed(2)}</td>
                      <td className="py-3 text-right text-rose-600 dark:text-rose-450">{run.drawdown.toFixed(2)}%</td>
                      <td className="py-3 text-center">
                        <span className="inline-flex items-center px-1.5 py-0.5 rounded text-[10px] font-bold bg-emerald-50 dark:bg-emerald-950/20 text-emerald-700 dark:text-emerald-400 border border-emerald-100 dark:border-emerald-900/30">
                          <CheckCircle className="h-3 w-3 mr-1" /> {run.status}
                        </span>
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
