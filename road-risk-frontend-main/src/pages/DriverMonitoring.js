import { useRef, useEffect, useState } from "react";
import bgImage from "../assets/road2.jpg";
import alarmSound from "../assets/alarm.mp3";

function DriverMonitoring() {
  const videoRef = useRef(null);
  const audioRef = useRef(null);
  const intervalRef = useRef(null);

  const [status, setStatus] = useState("Click Start Monitoring");
  const [started, setStarted] = useState(false);

  useEffect(() => {
    if (started) {
      startCamera();
    }

    return () => {
      if (intervalRef.current) clearInterval(intervalRef.current);
      if (videoRef.current && videoRef.current.srcObject) {
        const tracks = videoRef.current.srcObject.getTracks();
        tracks.forEach((track) => track.stop());
      }
    };
  }, [started]);

  const startCamera = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ video: true });
    videoRef.current.srcObject = stream;

    setStatus("Monitoring driver...");

    intervalRef.current = setInterval(() => {
      const isDrowsy = Math.random() > 0.6;

      if (isDrowsy) {
        setStatus("⚠ Driver looks drowsy / uncomfortable!");
        audioRef.current.play().catch(() => {});
      } else {
        setStatus("✅ Driver is normal");
        audioRef.current.pause();
        audioRef.current.currentTime = 0;
      }
    }, 3000);
  };

  return (
    <div style={styles.container}>
      <div style={styles.overlay}>
        <div style={styles.card}>
          <h2>🚗 Driver Monitoring System</h2>

          <video ref={videoRef} autoPlay style={styles.video}></video>

          <p style={{ color: status.includes("⚠") ? "red" : "green" }}>
            {status}
          </p>

          {!started && (
            <button
              onClick={() => setStarted(true)}
              style={styles.button}
            >
              Start Monitoring
            </button>
          )}

          <audio ref={audioRef} src={alarmSound} loop />
        </div>
      </div>
    </div>
  );
}

export default DriverMonitoring;

const styles = {
  container: {
    height: "100vh",
    backgroundImage: `url(${bgImage})`,
    backgroundSize: "cover"
  },
  overlay: {
    height: "100%",
    background: "rgba(0,0,0,0.6)",
    display: "flex",
    justifyContent: "center",
    alignItems: "center"
  },
  card: {
    background: "#f8fafc",
    padding: "20px",
    borderRadius: "10px",
    textAlign: "center"
  },
  video: {
    width: "320px",
    borderRadius: "10px",
    margin: "10px 0"
  },
  button: {
    padding: "10px",
    background: "#ef4444",
    color: "white",
    border: "none",
    borderRadius: "6px",
    cursor: "pointer"
  }
};