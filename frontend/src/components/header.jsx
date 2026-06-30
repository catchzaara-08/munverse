function Header() {
    return (
        <header className="header">

            <div>
                <h1>🌍 MUNVerse</h1>
                <p>United Nations General Assembly</p>
            </div>

            <div className="session-info">

                <div>
                    <strong>Committee</strong>
                    <p>UNGA</p>
                </div>

                <div>
                    <strong>Delegates</strong>
                    <p>3 Countries</p>
                </div>

                <div>
                    <strong>Status</strong>
                    <p>🟢 Live Debate</p>
                </div>

            </div>

        </header>
    );
}

export default Header;