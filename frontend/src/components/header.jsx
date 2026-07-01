import "../styles/Header.css";

function Header() {
    return (
        <header className="header">

            <div className="header-brand">

                <div className="header-logo" aria-hidden="true">
                    🌍
                </div>

                <div className="header-titles">
                    <h1>MUNVerse</h1>
                    <p>United Nations General Assembly</p>
                </div>

            </div>

            <div className="header-live">

                <span className="header-live-dot" aria-hidden="true" />

                <span className="header-live-label">Live Session</span>

            </div>

            <div className="session-info">

                <div className="session-info__item">
                    <strong>Committee</strong>
                    <p>UNGA</p>
                </div>

                <div className="session-info__item">
                    <strong>Delegates</strong>
                    <p>3 Countries</p>
                </div>

                <div className="session-info__item session-info__item--live">
                    <strong>Status</strong>
                    <p>
                        <span className="session-info__live-dot" aria-hidden="true" />
                        Live Debate
                    </p>
                </div>

            </div>

        </header>
    );
}

export default Header;
