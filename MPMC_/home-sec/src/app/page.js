"use client";
import { useState, useEffect } from "react";
import axios from "axios";
import Navbar from "@/components/navbar";


export default function Home() {
  const [recording, setRecording] = useState(false);
  const [streamKey, setStreamKey] = useState(Date.now());
  const [isMounted, setIsMounted] = useState(false);

  useEffect(() => {
    setIsMounted(true);
  }, []);


  const startRecording = async () => {
    try {
      const res = await axios.post("/py/start_recording");
      setStreamKey(Date.now());
      console.log(res.message);
      setRecording(true);
    } catch (error) {
      console.error("Error starting recording:", error);
    }
  };

  const stopRecording = async () => {
    try {
      const res = await axios.post("/py/stop_recording");
      setTimeout(() => { setStreamKey(Date.now()) }, 2000);
      console.log(res.message);
      setRecording(false);
    } catch (error) {
      console.error("Error stopping recording:", error);
    }
  };

  return (
    <main className="flex flex-col items-center">
      <Navbar />
      {isMounted && (
        <img
          key={streamKey}
          src={`/py/mjpeg?key=${streamKey}`}
          alt="Raspberry Pi Stream"
          className="w-1/2"
          width={300}
          height={200}
        />
      )}
      <div className="bg-background mt-4 min-h-screen p-6">
        <button
          onClick={recording ? stopRecording : startRecording}
          className={`px-4 py-2 text-white rounded m-2 ${recording ? "bg-red-600" : "bg-green-600"
            }`}
        >
          {recording ? "Stop Recording" : "Start Recording"}
        </button>
      </div>
    </main>
  );
}
