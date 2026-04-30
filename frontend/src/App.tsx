import { Routes, Route } from 'react-router-dom'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'

// Create Query Client
const queryClient = new QueryClient()

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <Routes>
        <Route path="/" element={<div className="flex items-center justify-center h-screen"><h1 className="text-4xl font-bold">DataPulse AI - Coming Soon</h1></div>} />
      </Routes>
    </QueryClientProvider>
  )
}

export default App
