import React, { useState } from 'react';
import { Outlet } from 'react-router-dom';
import { Sidebar } from './Sidebar';
import { Navbar } from './Navbar';

export const Layout: React.FC = () => {
  const [sidebarOpen, setSidebarOpen] = useState(false);

  return (
    <div className="flex h-screen overflow-hidden bg-slate-50 dark:bg-[#0c0f16] transition-colors duration-150">
      {/* Platform Sidebar */}
      <Sidebar isOpen={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      {/* Main Container */}
      <div className="flex flex-col flex-1 overflow-hidden">
        {/* Header Navbar */}
        <Navbar onMenuToggle={() => setSidebarOpen(prev => !prev)} />

        {/* Content Body */}
        <main className="flex-1 overflow-y-auto px-4 md:px-6 py-6 bg-slate-50 dark:bg-[#0c0f16]">
          <div className="max-w-7xl mx-auto">
            <Outlet />
          </div>
        </main>
      </div>
    </div>
  );
};
