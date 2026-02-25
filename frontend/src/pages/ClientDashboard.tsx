import { useEffect, useState } from "react";
import api from "../api/axios";

interface Quote {
  id: number;
  preferred_date: string;
  status: string;
  total_amount: string | null;
  created_at: string;
  address?: string;
}

interface Order {
  id: number;
  status: string;
  scheduled_date: string | null;
  created_at: string;
}

export default function ClientDashboard() {
  const [quotes, setQuotes] = useState<Quote[]>([]);
  const [orders, setOrders] = useState<Order[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    Promise.all([api.get("/quotes/list/"), api.get("/orders/")])
      .then(([q, o]) => {
        setQuotes(q.data.results ?? q.data ?? []);
        setOrders(o.data.results ?? o.data ?? []);
      })
      .catch(() => setError("Impossible de charger les données."))
      .finally(() => setLoading(false));
  }, []);

  const statusLabel = (s: string) =>
    ({ PENDING: "En attente", ACCEPTED: "Accepté", REFUSED: "Refusé", CONVERTED: "Converti" }[s] || s);
  const orderStatusLabel = (s: string) =>
    ({ PENDING: "En attente", IN_PROGRESS: "En cours", COMPLETED: "Terminé", CANCELLED: "Annulé" }[s] || s);

  const statusClass = (s: string) => {
    switch (s) {
      case "PENDING": return "bg-amber-100 text-amber-800";
      case "ACCEPTED": case "COMPLETED": return "bg-emerald-100 text-emerald-800";
      case "IN_PROGRESS": return "bg-blue-100 text-blue-800";
      default: return "bg-slate-100 text-slate-700";
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center py-20">
        <div className="animate-spin rounded-full h-10 w-10 border-2 border-blue-600 border-t-transparent" />
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 text-red-700 rounded-xl p-6 text-center">
        {error}
      </div>
    );
  }

  return (
    <div>
      <h1 className="text-2xl font-bold text-slate-800 mb-8">Mon espace</h1>

      <section className="mb-10">
        <h2 className="text-lg font-semibold text-slate-700 mb-4">Mes devis</h2>
        <div className="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden">
          {quotes.length === 0 ? (
            <p className="p-6 text-slate-500 text-center">Aucun devis pour le moment.</p>
          ) : (
            <ul className="divide-y divide-slate-100">
              {quotes.map((q) => (
                <li key={q.id} className="p-5 flex flex-wrap justify-between items-center gap-4 hover:bg-slate-50/50">
                  <div>
                    <span className="font-semibold text-slate-800">Devis #{q.id}</span>
                    <span className="text-slate-500 ml-2">{q.preferred_date}</span>
                    {q.address && <p className="text-slate-500 text-sm mt-1">{q.address}</p>}
                  </div>
                  <div className="flex items-center gap-4">
                    <span className="font-semibold text-blue-600">
                      {q.total_amount != null ? `${q.total_amount} €` : "—"}
                    </span>
                    <span className={`px-3 py-1 rounded-full text-sm font-medium ${statusClass(q.status)}`}>
                      {statusLabel(q.status)}
                    </span>
                  </div>
                </li>
              ))}
            </ul>
          )}
        </div>
      </section>

      <section>
        <h2 className="text-lg font-semibold text-slate-700 mb-4">Mes commandes</h2>
        <div className="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden">
          {orders.length === 0 ? (
            <p className="p-6 text-slate-500 text-center">Aucune commande.</p>
          ) : (
            <ul className="divide-y divide-slate-100">
              {orders.map((o) => (
                <li key={o.id} className="p-5 flex flex-wrap justify-between items-center gap-4 hover:bg-slate-50/50">
                  <div>
                    <span className="font-semibold text-slate-800">Commande #{o.id}</span>
                    <span className="text-slate-500 ml-2">{o.scheduled_date || "—"}</span>
                  </div>
                  <span className={`px-3 py-1 rounded-full text-sm font-medium ${statusClass(o.status)}`}>
                    {orderStatusLabel(o.status)}
                  </span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </section>
    </div>
  );
}
