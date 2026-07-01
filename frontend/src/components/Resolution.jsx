import "./../styles/Resolution.css";

function Resolution({ data }) {

    return (

        <div className="resolution-page">

            <div className="resolution-card">

                <h1>🌍 MUNVerse</h1>

                <h2>Final United Nations Resolution</h2>

                <hr />

                <div className="resolution-section">

                    <h3>📌 Agenda</h3>

                    <p>{data?.topic}</p>

                </div>

                <div className="resolution-section">

                    <h3>⚖ Judge's Verdict</h3>

                    <p>{data?.judge}</p>

                </div>

                <div className="resolution-section">

                    <h3>📚 Research Summary</h3>

                    <p>{data?.research}</p>

                </div>

                <div className="resolution-section">

                    <h3>📜 Final Resolution</h3>

                    <div className="resolution-box">

                        <pre>{data?.resolution}</pre>

                    </div>

                </div>

                <div className="resolution-footer">

                    <p>
                        Resolution adopted by the simulated
                        United Nations General Assembly.
                    </p>

                    <button
                        onClick={() => window.print()}
                    >
                        ⬇ Download Resolution (PDF)
                    </button>

                </div>

            </div>

        </div>

    );

}

export default Resolution;