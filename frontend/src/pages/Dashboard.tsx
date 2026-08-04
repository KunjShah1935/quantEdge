import React from 'react';
import { useQuery } from '@tanstack/react-query';
import axios from 'axios';
import { AreaChart, Area, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Activity, TrendingUp, Cpu, Landmark, ArrowUpRight, ArrowDownRight, RefreshCw } from 'lucide-react';

// Mock chart data (Bloomberg/TradingView style historic net asset value)
const performanceData = [
  { time: '09:30', value: 1210000 },
  { time: '10:30', value: 1215000 },
  { time: '11:30', value: 1208000 },
  { time: '12:30', value: 1222000 },
  { time: '13:30', value: 1235000 },
  { time: '14:30', value: 1229000 },
  { time: '15:30', value: 1241000 },
  { time: '16:00', value: 1245680 },
];

const mockSignals = [
  { id: 1, ticker: 'AAPL', type: 'BUY', price: 174.50, size: 500, time: '15:54:21', status: 'EXECUTED' },
  { id: 2, ticker: 'NVDA', type: 'BUY', price: 875.20, size: 200, time: '15:48:10', status: 'EXECUTED' },
  { id: 3, ticker: 'MSFT', type: 'SELL', price: 420.15, size: 300, time: '15:31:05', status: 'EXECUTED' },
  { id: 4, ticker: 'TSLA', type: 'SELL', price: 171.05, size: 1000, time: '15:15:42', status: 'FILLED' },
];

export const Dashboard: React.FC = () => {
  // Query backend status using Axios and TanStack Query
  const { data: healthData, isLoading, isError, refetch, isRefetching } = useQuery({
    queryKey: ['health'],
    queryFn: async () => {
      const response = await axios.get('http://localhost:8000/health');
      return response.data;
    },
    retry: 1,
    refetchInterval: 10000, // Poll every 10s
  });

  return (
    <div className="space-y-6">
      {/* Upper Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
        {/* Net Asset Value */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex justify-between items-start">
            <div>
              <p className="text-xs font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider">Net Liquidity</p>
              <h3 className="text-2xl font-bold font-mono mt-1 text-slate-900 dark:text-slate-50">$1,245,680.00</h3>
            </div>
            <div className="p-2 bg-indigo-50 dark:bg-indigo-950/40 rounded text-indigo-600 dark:text-indigo-400">
              <Landmark className="h-5 w-5" />
            </div>
          </div>
          <div className="flex items-center mt-3 text-xs">
            <span className="flex items-center text-emerald-600 dark:text-emerald-400 font-semibold font-mono bg-emerald-50 dark:bg-emerald-950/30 px-1.5 py-0.5 rounded">
              <ArrowUpRight className="h-3 w-3 mr-0.5" /> +1.28%
            </span>
            <span className="text-slate-500 dark:text-slate-400 ml-2 font-mono">+$15,680.00 (Today)</span>
          </div>
        </div>

        {/* 24h PnL */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex justify-between items-start">
            <div>
              <p className="text-xs font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider">24h Net Realized PnL</p>
              <h3 className="text-2xl font-bold font-mono mt-1 text-slate-900 dark:text-slate-50">+$14,200.00</h3>
            </div>
            <div className="p-2 bg-emerald-50 dark:bg-emerald-950/40 rounded text-emerald-600 dark:text-emerald-400">
              <TrendingUp className="h-5 w-5" />
            </div>
          </div>
          <div className="flex items-center mt-3 text-xs">
            <span className="flex items-center text-emerald-600 dark:text-emerald-400 font-semibold font-mono bg-emerald-50 dark:bg-emerald-950/30 px-1.5 py-0.5 rounded">
              <ArrowUpRight className="h-3 w-3 mr-0.5" /> +6.4%
            </span>
            <span className="text-slate-500 dark:text-slate-400 ml-2">Vs average daily target</span>
          </div>
        </div>

        {/* Active Strategies */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex justify-between items-start">
            <div>
              <p className="text-xs font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider">Active Bots</p>
              <h3 className="text-2xl font-bold font-mono mt-1 text-slate-900 dark:text-slate-50">12 / 15</h3>
            </div>
            <div className="p-2 bg-amber-50 dark:bg-amber-950/40 rounded text-amber-600 dark:text-amber-400">
              <Cpu className="h-5 w-5" />
            </div>
          </div>
          <div className="flex items-center mt-3 text-xs">
            <span className="text-emerald-600 dark:text-emerald-400 font-semibold">4 Market Makers</span>
            <span className="text-slate-400 dark:text-slate-500 mx-1.5">|</span>
            <span className="text-slate-500 dark:text-slate-400">8 Momentum Bots</span>
          </div>
        </div>

        {/* Platform Status */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
          <div className="flex justify-between items-start">
            <div>
              <p className="text-xs font-semibold text-slate-500 dark:text-slate-400 uppercase tracking-wider">Gateway Status</p>
              <div className="flex items-center mt-1 space-x-2">
                <span className={`h-2.5 w-2.5 rounded-full ${isLoading ? 'bg-amber-500 animate-pulse' : isError ? 'bg-rose-500' : 'bg-emerald-500'}`}></span>
                <span className="text-base font-bold text-slate-900 dark:text-slate-50 uppercase font-mono">
                  {isLoading ? 'PINGING...' : isError ? 'OFFLINE' : 'ONLINE'}
                </span>
              </div>
            </div>
            <button 
              onClick={() => refetch()}
              disabled={isRefetching}
              className="p-2 bg-slate-50 dark:bg-slate-800 hover:bg-slate-100 dark:hover:bg-slate-700 text-slate-500 dark:text-slate-400 rounded transition border border-slate-200 dark:border-slate-700 cursor-pointer disabled:opacity-50"
            >
              <RefreshCw className={`h-4 w-4 ${isRefetching ? 'animate-spin' : ''}`} />
            </button>
          </div>
          <div className="flex items-center mt-3 text-xs justify-between">
            <span className="text-slate-500 dark:text-slate-400">
              Database: <span className="font-mono font-semibold text-slate-700 dark:text-slate-300">{healthData?.database || 'Unknown'}</span>
            </span>
            <span className="text-slate-500 dark:text-slate-400">
              API: <span className="font-mono font-semibold text-slate-700 dark:text-slate-300">{healthData?.api || 'Unknown'}</span>
            </span>
          </div>
        </div>
      </div>

      {/* Main Charts & Signals Grid */}
      <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
        {/* Equity Chart (Spans 2 columns) */}
        <div className="xl:col-span-2 bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded flex flex-col">
          <div className="flex justify-between items-center mb-6">
            <div>
              <h4 className="font-bold text-slate-900 dark:text-slate-50">Intraday Equity Curve</h4>
              <p className="text-xs text-slate-500 dark:text-slate-400">Real-time performance tracking of capital allocations</p>
            </div>
            <div className="flex space-x-1.5 bg-slate-100 dark:bg-slate-800 p-0.5 rounded text-xs">
              <button className="px-2.5 py-1 bg-white dark:bg-[#121620] dark:text-slate-100 font-semibold shadow-xs rounded border border-slate-200 dark:border-slate-700">1D</button>
              <button className="px-2.5 py-1 text-slate-500 dark:text-slate-400 hover:text-slate-950 dark:hover:text-slate-100 font-semibold">1W</button>
              <button className="px-2.5 py-1 text-slate-500 dark:text-slate-400 hover:text-slate-950 dark:hover:text-slate-100 font-semibold">1M</button>
              <button className="px-2.5 py-1 text-slate-500 dark:text-slate-400 hover:text-slate-950 dark:hover:text-slate-100 font-semibold">YTD</button>
            </div>
          </div>

          <div className="h-72 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <AreaChart data={performanceData} margin={{ top: 5, right: 5, left: 10, bottom: 5 }}>
                <defs>
                  <linearGradient id="colorValue" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#6366f1" stopOpacity={0.2}/>
                    <stop offset="95%" stopColor="#6366f1" stopOpacity={0.0}/>
                  </linearGradient>
                </defs>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="var(--color-slate-800)" className="stroke-slate-200 dark:stroke-slate-800" />
                <XAxis 
                  dataKey="time" 
                  tick={{ fill: '#64748b', fontSize: 10, fontFamily: 'monospace' }} 
                  stroke="#475569" 
                  axisLine={false} 
                  tickLine={false}
                />
                <YAxis 
                  domain={['dataMin - 10000', 'dataMax + 10000']} 
                  tick={{ fill: '#64748b', fontSize: 10, fontFamily: 'monospace' }} 
                  stroke="#475569"
                  axisLine={false}
                  tickLine={false}
                  tickFormatter={(v) => `$${(v / 1000).toFixed(0)}k`}
                />
                <Tooltip 
                  formatter={(value: any) => [`$${Number(value).toLocaleString()}`, 'Portfolio Value']}
                  contentStyle={{ backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '4px', color: '#f8fafc', fontFamily: 'monospace', fontSize: '12px' }}
                />
                <Area type="monotone" dataKey="value" stroke="#6366f1" strokeWidth={2} fillOpacity={1} fill="url(#colorValue)" />
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Live System Logging / Feed */}
        <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded flex flex-col justify-between">
          <div>
            <div className="flex justify-between items-center mb-4">
              <h4 className="font-bold text-slate-900 dark:text-slate-50">System Logs</h4>
              <span className="flex items-center text-[10px] uppercase font-bold tracking-wider text-indigo-600 dark:text-indigo-400 bg-indigo-50 dark:bg-indigo-950/30 px-1.5 py-0.5 rounded">
                <Activity className="h-3 w-3 mr-1 animate-pulse" /> Live Engine Feed
              </span>
            </div>
            <div className="space-y-3 font-mono text-[11px] leading-relaxed max-h-64 overflow-y-auto pr-1">
              <div className="text-emerald-600 dark:text-emerald-400">
                <span className="text-slate-400 dark:text-slate-500">[13:46:12]</span> INFO: Database handshake verified. 0.2ms latency.
              </div>
              <div className="text-slate-700 dark:text-slate-300">
                <span className="text-slate-400 dark:text-slate-500">[13:45:00]</span> INFO: Starting strategy host. Loaded 4 scripts.
              </div>
              <div className="text-slate-700 dark:text-slate-300">
                <span className="text-slate-400 dark:text-slate-500">[13:40:55]</span> DEBUG: Loaded config.env containing DB_URL.
              </div>
              <div className="text-amber-600 dark:text-amber-400">
                <span className="text-slate-400 dark:text-slate-500">[13:30:12]</span> WARN: Exchange socket connection reset. Reconnected in 12ms.
              </div>
              <div className="text-slate-700 dark:text-slate-300">
                <span className="text-slate-400 dark:text-slate-500">[13:10:04]</span> INFO: System boot sequence initiated. version=1.0.0
              </div>
            </div>
          </div>
          <div className="border-t border-slate-100 dark:border-slate-800 pt-3 mt-4 text-[10px] text-slate-500 dark:text-slate-400 text-center font-mono">
            Logs stream in real-time from FastAPI stdout.
          </div>
        </div>
      </div>

      {/* Execution Signals Table */}
      <div className="bg-white dark:bg-[#121620] border border-slate-200 dark:border-[#222836] p-5 rounded">
        <h4 className="font-bold text-slate-900 dark:text-slate-50 mb-4">Intraday Execution Log</h4>
        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-xs">
            <thead>
              <tr className="border-b border-slate-200 dark:border-[#222836] text-slate-500 dark:text-slate-400 uppercase tracking-wider font-semibold">
                <th className="py-2.5 pb-3">Time</th>
                <th className="py-2.5 pb-3">Symbol</th>
                <th className="py-2.5 pb-3">Action</th>
                <th className="py-2.5 pb-3 text-right">Price</th>
                <th className="py-2.5 pb-3 text-right">Qty</th>
                <th className="py-2.5 pb-3 text-right">Total Value</th>
                <th className="py-2.5 pb-3 text-center">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-slate-800/50 font-mono text-slate-800 dark:text-slate-300">
              {mockSignals.map((sig) => {
                const totalValue = sig.price * sig.size;
                return (
                  <tr key={sig.id} className="hover:bg-slate-50 dark:hover:bg-slate-800/30">
                    <td className="py-3 text-slate-500 dark:text-slate-400">{sig.time}</td>
                    <td className="py-3 font-bold text-slate-900 dark:text-slate-50">{sig.ticker}</td>
                    <td className="py-3">
                      <span className={`px-1.5 py-0.5 rounded font-semibold text-[10px] ${
                        sig.type === 'BUY' 
                          ? 'bg-emerald-50 dark:bg-emerald-950/30 text-emerald-600 dark:text-emerald-400' 
                          : 'bg-rose-50 dark:bg-rose-950/30 text-rose-600 dark:text-rose-400'
                      }`}>
                        {sig.type}
                      </span>
                    </td>
                    <td className="py-3 text-right">${sig.price.toFixed(2)}</td>
                    <td className="py-3 text-right">{sig.size.toLocaleString()}</td>
                    <td className="py-3 text-right font-semibold">${totalValue.toLocaleString(undefined, { minimumFractionDigits: 2 })}</td>
                    <td className="py-3 text-center">
                      <span className="inline-flex items-center px-1.5 py-0.5 rounded-full text-[10px] font-semibold bg-slate-100 dark:bg-slate-800 text-slate-700 dark:text-slate-300">
                        {sig.status}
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
  );
};
