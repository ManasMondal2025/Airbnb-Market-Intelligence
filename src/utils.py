def fill_host_experience(df):
    """Use reported host tenure when the host start date is missing."""
    years = df["host_experience"]
    if "hosts_time_as_host_years" in df.columns:
        years = years.fillna(df["hosts_time_as_host_years"])
    if years.notna().any():
        years = years.fillna(years.median())
    df["host_experience"] = years
