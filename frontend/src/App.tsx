import { Navigate, Route, Routes } from "react-router-dom";
import { Startup } from "./pages/Startup";

export default function App() {
  return (
    <main className="grid min-h-screen place-items-center bg-slate-50 p-5 text-slate-900">
      <Routes>
        <Route path="/" element={<Startup />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </main>
  );
}
