import { useEffect, useState } from "react";
import { api } from "./api";

export default function App() {
  const [feed, setFeed] = useState([]);
  const [leaders, setLeaders] = useState([]);

  useEffect(() => {
    api.get("feed/").then(res => setFeed(res.data));
    api.get("leaderboard/").then(res => setLeaders(res.data));
  }, []);

  return (
    <div className="min-h-screen bg-gray-100 p-6 grid grid-cols-3 gap-6">
      
      {/* FEED */}
      <div className="col-span-2 space-y-4">
        <h1 className="text-3xl font-bold text-blue-600">
          Community Feed
        </h1>

        {feed.map(post => (
          <div
            key={post.id}
            className="bg-white p-4 rounded shadow"
          >
            <p className="text-gray-800">{post.content}</p>
            <p className="text-sm text-gray-500 mt-2">
              👍 {post.likes}
            </p>
          </div>
        ))}
      </div>

      {/* LEADERBOARD */}
      <div className="bg-white p-4 rounded shadow">
        <h2 className="text-xl font-bold text-red-600 mb-3">
          Leaderboard (24h)
        </h2>

        {leaders.map((l, i) => (
          <div
            key={i}
            className="flex justify-between py-1"
          >
            <span>{l.user__username}</span>
            <span className="font-semibold">{l.total}</span>
          </div>
        ))}
      </div>

    </div>
  );
}
