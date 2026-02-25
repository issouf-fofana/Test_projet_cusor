import { useEffect, useState } from "react";
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from "chart.js";
import { Bar } from "react-chartjs-2";
import api from "../api/axios";

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

interface Stats {
  total_clients: number;
  total_orders: number;
  orders_this_month: number;
  monthly_revenue: number;
  pending_quotes: number;
}

interface TopService {
  service_id: number;
  service_name: string;
  count: number;
}

interface Quote {
  id: number;
  client: number;
  preferred_date: string;
  status: string;
  total_amount: string | null;
  address: string;
  created_at: string;
}

export default function AdminDashboard() {
  const [stats, setStats] = useState<Stats | null>(null);
  const [topServices, setTopServices] = useState<TopService[]>([]);
  const [chartData, setChartData] = useState<{ labels: string[]; data: number[] }>({ labels: [], data: [] });
  const [quotes, setQuotes] = useState<Quote[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    Promise.all([
      api.get("/dashboard/stats/").catch(() => ({ data: null })),
      api.get("/dashboard/top-services/").catch(() => ({ data: { items: [] } })),
      api.get("/dashboard/chart-data/").catch(() => ({ data: { labels: [], data: [] } })),
      api.get("/quotes/list/").catch(() => ({ data: [] })),
    ])
      .then(([s, t, c, q]) => {
        setStats(s.data);
        setTopServices(t.data?.items || []);
        setChartData({ labels: c.data?.labels || [], data: c.data?.data || [] });
        setQuotes(q.data?.results ?? q.data ?? []);
      })
      .catch(() => setError("Erreur lors du chargement."))
      .finally(() => setLoading(false));
  }, []);

  const chartOptions = {
    responsive: true,
    plugins: {
      legend: { display: false },
      title: { display: true, text: "Revenus par mois (€)" },
    },
    scales: {
      y: { beginAtZero: true },
    },
  };

  const chartConfig = {
    labels: chartData.labels,
    datasets: [
      {
        label: "Revenus (€)",
        data: chartData.data,
        backgroundColor: "rgba(59, 130, 246, 0.5)",
        borderColor: "rgb(59, 130, 246)",
        borderWidth: 1,
      },
    ],
  };

  const quoteStatusLabel: Record<string, string> = {
    PENDING: "En attente",
    ACCEPTED: "Accepté",
    REFUSED: "Refusé",
    CONVERTED: "Converti",
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center py-20">
        <div className="animate-spin rounded-full h-10 w-10 border-2 border-blue-600 border-t-transparent" />
      </div>
    );
  }

  return (
    <div>
      <h1 className="text-2xl font-bold text-slate-800 mb-8">Dashboard Admin</h1>
      {error && (
        <div className="mb-6 p-4 rounded-xl bg-amber-50 border border-amber-200 text-amber-800">{error}</div>
      )}

      {stats && (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
          <div className="bg-white p-5 rounded-xl shadow-sm border border-slate-200">
            <p className="text-sm text-slate-500 mb-1">Clients</p>
            <p className="text-2xl font-bold text-slate-800">{stats.total_clients}</p>
          </div>
          <div className="bg-white p-5 rounded-xl shadow-sm border border-slate-200">
            <p className="text-sm text-slate-500 mb-1">Commandes totales</p>
            <p className="text-2xl font-bold text-slate-800">{stats.total_orders}</p>
          </div>
          <div className="bg-white p-5 rounded-xl shadow-sm border border-slate-200">
            <p className="text-sm text-slate-500 mb-1">Revenus du mois</p>
            <p className="text-2xl font-bold text-blue-600">{Number(stats.monthly_revenue).toFixed(2)} €</p>
          </div>
          <div className="bg-white p-5 rounded-xl shadow-sm border border-slate-200">
            <p className="text-sm text-slate-500 mb-1">Devis en attente</p>
            <p className="text-2xl font-bold text-amber-600">{stats.pending_quotes}</p>
          </div>
        </div>
      )}

      <div className="mb-8">
        <h2 className="text-lg font-semibold text-slate-700 mb-4">Devis</h2>
        <div className="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden">
          {quotes.length === 0 ? (
            <p className="p-6 text-slate-500 text-center">Aucun devis.</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-slate-50 border-b border-slate-200">
                  <tr>
                    <th className="text-left py-3 px-4 text-sm font-semibold text-slate-700">#</th>
                    <th className="text-left py-3 px-4 text-sm font-semibold text-slate-700">Date souhaitée</th>
                    <th className="text-left py-3 px-4 text-sm font-semibold text-slate-700">Adresse</th>
                    <th className="text-left py-3 px-4 text-sm font-semibold text-slate-700">Montant</th>
                    <th className="text-left py-3 px-4 text-sm font-semibold text-slate-700">Statut</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {quotes.map((q) => (
                    <tr key={q.id} className="hover:bg-slate-50/50">
                      <td className="py-3 px-4 font-medium text-slate-800">{q.id}</td>
                      <td className="py-3 px-4 text-slate-600">{q.preferred_date}</td>
                      <td className="py-3 px-4 text-slate-600 max-w-xs truncate">{q.address}</td>
                      <td className="py-3 px-4 font-medium text-blue-600">
                        {q.total_amount != null ? `${q.total_amount} €` : "—"}
                      </td>
                      <td className="py-3 px-4">
                        <span
                          className={`inline-block px-3 py-1 rounded-full text-sm font-medium ${
                            q.status === "PENDING"
                              ? "bg-amber-100 text-amber-800"
                              : q.status === "ACCEPTED"
                              ? "bg-emerald-100 text-emerald-800"
                              : "bg-slate-100 text-slate-700"
                          }`}
                        >
                          {quoteStatusLabel[q.status] || q.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>

      <div className="grid md:grid-cols-2 gap-8">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
          <h2 className="text-lg font-semibold text-slate-700 mb-4">Revenus mensuels</h2>
          {chartData.labels.length > 0 ? (
            <Bar options={chartOptions} data={chartConfig} />
          ) : (
            <p className="text-slate-500 py-8 text-center">Aucune donnée.</p>
          )}
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
          <h2 className="text-lg font-semibold text-slate-700 mb-4">Services les plus demandés</h2>
          {topServices.length === 0 ? (
            <p className="text-slate-500 py-8 text-center">Aucune donnée.</p>
          ) : (
            <ul className="space-y-3">
              {topServices.map((s) => (
                <li key={s.service_id} className="flex justify-between items-center py-2 border-b border-slate-100 last:border-0">
                  <span className="text-slate-700">{s.service_name}</span>
                  <span className="font-semibold text-blue-600">{s.count}</span>
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </div>
  );
}
