function Resolution({ data }) {
  return (
    <div className="resolution">

      <h1>📜 Final UN Resolution</h1>

      <h2>{data.topic}</h2>

      <div className="resolution-box">
        <pre>{data.resolution}</pre>
      </div>

    </div>
  );
}

export default Resolution;