import { useNavigate } from "react-router-dom";
import roadImg from "../assets/road.jpg";

function Home() {
  const navigate = useNavigate();

  return (
    <div style={styles.container}>
      
      {/* APP NAME */}
      <h2 style={styles.appName}>🚦 Life Lane</h2>

      <div style={styles.hero}>
        
        {/* LEFT CONTENT */}
        <div style={styles.left}>
          <h1 style={styles.title}>
            Smarter Roads. <br /> Safer Lives.
          </h1>

          <p style={styles.desc}>
            Life Lane is an AI-powered road safety system that detects potholes,
            poor lighting, and driver drowsiness in real-time — helping prevent
            accidents before they happen.
          </p>

          {/* IMPACT QUOTE */}
          <div style={styles.quoteBox}>
            <p style={styles.quote}>
              “Every second matters. One alert can save a life.”
            </p>
          </div>

          {/* BUTTONS */}
          <div style={styles.buttonGroup}>
            <button style={styles.button} onClick={() => navigate("/upload")}>
              Analyze Road
            </button>

            <button
              style={styles.buttonSecondary}
              onClick={() => navigate("/driver-monitoring")}
            >
              Driver Monitoring
            </button>

            <button
              style={styles.buttonSecondary}
              onClick={() => navigate("/complaint")}
            >
              Report Issue
            </button>
          </div>
        </div>

        {/* RIGHT IMAGE */}
        <div style={styles.right}>
          <img src={roadImg} alt="road" style={styles.image} />
        </div>
      </div>
    </div>
  );
}

export default Home;

const styles = {
  container: {
    background: "#0f172a",
    minHeight: "100vh",
    color: "white",
    padding: "40px"
  },

  appName: {
    fontSize: "22px",
    fontWeight: "bold",
    color: "#38bdf8",
    marginBottom: "30px"
  },

  hero: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    gap: "40px",
    flexWrap: "wrap"
  },

  left: {
    flex: 1,
    minWidth: "300px"
  },

  right: {
    flex: 1,
    display: "flex",
    justifyContent: "center",
    minWidth: "300px"
  },

  title: {
    fontSize: "48px",
    marginBottom: "20px",
    lineHeight: "1.2"
  },

  desc: {
    color: "#cbd5e1",
    maxWidth: "500px",
    fontSize: "18px",
    lineHeight: "1.6",
    marginBottom: "25px"
  },

  quoteBox: {
    background: "#1e293b",
    padding: "15px",
    borderLeft: "4px solid #ef4444",
    borderRadius: "8px",
    marginBottom: "25px"
  },

  quote: {
    fontStyle: "italic",
    color: "#f1f5f9",
    fontSize: "16px"
  },

  image: {
    width: "100%",
    maxWidth: "420px",
    borderRadius: "16px",
    boxShadow: "0 10px 30px rgba(0,0,0,0.4)"
  },

  buttonGroup: {
    display: "flex",
    flexWrap: "wrap",
    gap: "12px"
  },

  button: {
    padding: "12px 18px",
    background: "#ef4444",
    color: "white",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
    fontWeight: "bold"
  },

  buttonSecondary: {
    padding: "12px 18px",
    background: "#1e293b",
    color: "white",
    border: "1px solid #475569",
    borderRadius: "8px",
    cursor: "pointer"
  }
};