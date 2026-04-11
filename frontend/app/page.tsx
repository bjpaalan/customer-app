"use client";

import { useEffect, useState } from "react";

type ApiResponse = {
  page: number;
  limit: number;
  total: number;
  data: Customer[];
};

type Customer = {
  id: number;
  first_name?: string;
  last_name?: string;
  email?: string;
  gender?: string;
  ip_address?: string;
  company?: string;
  city?: string;
  title?: string;
  website?: string;
};

export default function Home() {
  const [customers, setCustomers] = useState<Customer[]>([]);
  const [page, setPage] = useState<number>(1);
  const [search, setSearch] = useState<string>("");
  const [loading, setLoading] = useState<boolean>(false);
  const formatUrl = (url?: string) => {
    if (!url) return "";
    return url.startsWith("http") ? url : `https://${url}`;
  };

  useEffect(() => {
    const fetchData = async () => {
      setLoading(true);
      const res = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/customers?page=${page}&limit=10&search=${search}`
      );

      const data: ApiResponse = await res.json();
      setCustomers(data.data);
      setLoading(false);
    };

    fetchData();
  }, [page, search]);

  return (
    <div className="p-4 max-w-5xl mx-auto">
      <h1 className="text-2xl font-bold mb-4">Customers</h1>

      <input
        className="w-full p-2 border rounded mb-4"
        type="text"
        placeholder="Search"
        value={search}
        onChange={(e) => {
          setPage(1);
          setSearch(e.target.value);
        }}
      />

      <div className="overflow-x-auto">
        <table className="min-w-full border border-gray-200 rounded-lg overflow-hidden">
          <thead className="bg-gray-100 text-left">
            <tr>
              <th className="p-3 text-sm">Name</th>
              <th className="p-3 text-sm">Email</th>
              <th className="p-3 text-sm">Gender</th>
              <th className="p-3 text-sm">City</th>
              <th className="p-3 text-sm">Company</th>
              <th className="p-3 text-sm">Title</th>
              <th className="p-3 text-sm">Website</th>
            </tr>
          </thead>

          <tbody>
            {loading && (
              <tr>
                <td colSpan={3} className="text-center p-4 text-gray-500">
                  Loading data...
                </td>
              </tr>
            )}
            {customers.length === 0 && !loading ? (
              <tr>
                <td colSpan={3} className="text-center p-4 text-gray-500">
                  No customer found
                </td>
              </tr>
            ) : (
              customers.map((c) => (
                <tr key={c.id} className="border-t hover:bg-gray-50">
                  <td className="p-3 text-sm truncate max-w-[150px]">
                    {c.first_name} {c.last_name}
                  </td>

                  <td className="p-3 text-sm">
                    {c.email}
                  </td>

                  <td className="p-3 text-sm truncate max-w-[150px]">
                    {c.gender}
                  </td>

                  <td className="p-3 text-sm truncate max-w-[150px]">
                    {c.city}
                  </td>

                  <td className="p-3 text-sm truncate max-w-[150px]">
                    {c.company}
                  </td>

                  <td className="p-3 text-sm truncate max-w-[200px]">
                    {c.title}
                  </td>

                  <td className="p-3 text-sm truncate max-w-[200px]">
                    {c.website && (
                      <a
                        href={formatUrl(c.website)}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="text-blue-600 underline"
                      >
                        Visit Website
                      </a>
                    )}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>

      <div className="flex gap-2 mt-4">
        <button
          className="px-3 py-1 border rounded disabled:opacity-50"
          onClick={() => setPage((p) => p - 1)}
          disabled={page === 1}
        >
          Prev
        </button>

        <button
          className="px-3 py-1 border rounded"
          onClick={() => setPage((p) => p + 1)}
        >
          Next
        </button>
      </div>
    </div>
  );
}