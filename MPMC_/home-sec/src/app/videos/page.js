"use client";
import { useState, useEffect } from "react";
import axios from "axios";
import Navbar from "@/components/navbar";

export default function VideoBrowser() {
  const [files, setFiles] = useState([]);
  const [currentPath, setCurrentPath] = useState("");
  const [selectedVideo, setSelectedVideo] = useState(null);
  useEffect(() => {
    fetchFiles(currentPath);
  }, [currentPath]);

  const fetchFiles = async (path) => {
    try {
      const res = await axios.get(`/py/files?path=${path}`);
      setFiles(res.data);
    } catch (error) {
      console.error("Error fetching files", error);
    }
  };

  return (
    <main className="min-h-screen bg-gray-800">
      <Navbar />
      <h1 className="p-6 text-2xl font-bold mb-4">Video Browser</h1>
      {selectedVideo ? (
        <div className="bg-gray-600 p-4 rounded shadow">
          <button onClick={() => setSelectedVideo(null)} className="mb-4 text-black-500">
            ⬅ Back
          </button>
          <video controls autoPlay className="w-1/2">
            <source src={`/py/stream/${selectedVideo}`} type="video/mp4"/>
          </video>
        </div>
      ) : (
        <>
          {currentPath && (
            <button onClick={() => setCurrentPath(currentPath.split("/").slice(0, -1).join("/"))} className="mb-4 text-black-500">
              ⬅ Back
            </button>
          )}
          <ul className="bg-gray-600 p-4 rounded shadow">
            {files.map((file) => (
              <li key={file.name} className="p-2 border-b">
                {file.is_dir ? (
                  <button onClick={() => setCurrentPath(`${currentPath}/${file.name}`)} className="text-black-500 hover:text-primary">
                    📁 {file.name}
                  </button>
                ) : (
                  <button onClick={() => setSelectedVideo(`${currentPath}/${file.name}`)} className="text-black-600 hover:text-primary">
                    🎥 {file.name}
                  </button>
                )}
              </li>
            ))}
          </ul>
        </>
      )}
    </main>
  );
}
