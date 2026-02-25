import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Navbar() {
  const { user, logout, isAdmin } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/");
  };

  return (
    <nav className="bg-white border-b border-slate-200 shadow-sm">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center gap-8">
            <Link
              to="/"
              className="text-lg font-bold text-slate-800 hover:text-blue-600 transition"
            >
              Services à Domicile
            </Link>
            <Link
              to="/services"
              className="text-slate-600 hover:text-blue-600 font-medium transition"
            >
              Services
            </Link>
            {user && (
              <Link
                to="/quote"
                className="text-slate-600 hover:text-blue-600 font-medium transition"
              >
                Demander un devis
              </Link>
            )}
          </div>
          <div className="flex items-center gap-3">
            {user ? (
              <>
                {isAdmin && (
                  <Link
                    to="/admin"
                    className="px-3 py-2 rounded-lg text-slate-600 hover:bg-slate-100 font-medium transition"
                  >
                    Admin
                  </Link>
                )}
                <Link
                  to="/dashboard"
                  className="px-3 py-2 rounded-lg text-slate-600 hover:bg-slate-100 font-medium transition"
                >
                  Mon espace
                </Link>
                <span className="text-slate-500 text-sm hidden sm:inline">{user.email}</span>
                <button
                  onClick={handleLogout}
                  className="px-4 py-2 rounded-lg bg-slate-100 text-slate-700 font-medium hover:bg-slate-200 transition"
                >
                  Déconnexion
                </button>
              </>
            ) : (
              <>
                <Link
                  to="/login"
                  className="px-4 py-2 rounded-lg text-slate-600 hover:bg-slate-100 font-medium transition"
                >
                  Connexion
                </Link>
                <Link
                  to="/register"
                  className="px-4 py-2 rounded-lg bg-blue-600 text-white font-medium hover:bg-blue-700 transition"
                >
                  Inscription
                </Link>
              </>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
}
