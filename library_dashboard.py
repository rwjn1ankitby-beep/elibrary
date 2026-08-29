import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns


class LibraryDashboard:
    def __init__(self, file_path):
        self.file_path = os.path.abspath(file_path)
        self.data = None

    def load_data(self):
        try:
            if not os.path.exists(self.file_path):
                raise FileNotFoundError(self.file_path)

            self.data = pd.read_csv(self.file_path, encoding="utf-8-sig")

            # Normalize column names in case of stray whitespace/case issues
            self.data.columns = self.data.columns.str.strip()

            required_columns = [
                "Transaction ID", "Date", "User ID",
                "Book Title", "Genre", "Borrowing Duration (Days)"
            ]
            missing = [col for col in required_columns if col not in self.data.columns]
            if missing:
                raise ValueError(f"Missing required column(s): {', '.join(missing)}")

            rows_before = len(self.data)

            # Coerce types, tracking how many values fail conversion
            self.data["Date"] = pd.to_datetime(self.data["Date"], errors="coerce")
            self.data["Borrowing Duration (Days)"] = pd.to_numeric(
                self.data["Borrowing Duration (Days)"], errors="coerce"
            )

            bad_dates = self.data["Date"].isna().sum()
            bad_durations = self.data["Borrowing Duration (Days)"].isna().sum()
            if bad_dates:
                print(f"Warning: {bad_dates} row(s) had unparseable dates.")
            if bad_durations:
                print(f"Warning: {bad_durations} row(s) had invalid borrowing duration values.")

            self.data["Month"] = self.data["Date"].dt.to_period("M").astype(str)
            self.data["Day"] = self.data["Date"].dt.dayofweek

            self.data = self.data.drop_duplicates()

            # Only drop rows where a REQUIRED column is missing, not any column
            rows_before_dropna = len(self.data)
            self.data = self.data.dropna(subset=required_columns)
            dropped = rows_before_dropna - len(self.data)
            if dropped:
                print(f"Dropped {dropped} row(s) with missing required values.")

            print(f"Rows loaded: {rows_before} -> {len(self.data)} after cleaning.")

            self.validate_data()
            print("Data loaded successfully.")

        except FileNotFoundError:
            print(f"File not found: {self.file_path}")
        except ValueError as e:
            print(f"Validation error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred while loading data: {e}")

    def validate_data(self):
        if self.data is None or self.data.empty:
            raise ValueError("Data is empty after loading. Please check the CSV file.")

        if (self.data["Borrowing Duration (Days)"] < 0).any():
            raise ValueError("Borrowing Duration (Days) contains negative values.")

        print("Data validation passed. No issues found.")
        return None

    def _is_ready(self):
        """Common guard used by every method that needs loaded, non-empty data."""
        if self.data is None:
            print("Data not loaded. Please load the data first.")
            return False
        if self.data.empty:
            print("Dataset is empty. Nothing to show.")
            return False
        return True

    def calculate_statistics(self):
        if not self._is_ready():
            return {}

        book_counts = self.data["Book Title"].value_counts()
        most_borrowed_book = book_counts.idxmax()

        average_borrowing_duration = np.mean(self.data["Borrowing Duration (Days)"])
        busiest_day = self.data["Date"].dt.day_name().value_counts().idxmax()

        statistics = {
            "Most Borrowed Book": most_borrowed_book,
            "Average Borrowing Duration (Days)": round(average_borrowing_duration, 2),
            "Busiest Day": busiest_day
        }
        return statistics

    def filter_transactions(self, genre=None, start_date=None, end_date=None,
                             min_duration=None, max_duration=None):
        if not self._is_ready():
            return pd.DataFrame()

        try:
            filtered_data = self.data.copy()

            if genre:
                available_genres = set(filtered_data["Genre"].str.lower())
                if str(genre).lower() not in available_genres:
                    print(f"Warning: genre '{genre}' not found in dataset. "
                          f"Available genres: {sorted(available_genres)}")
                filtered_data = filtered_data[filtered_data["Genre"].str.lower() == str(genre).lower()]

            if start_date:
                start_date = pd.to_datetime(start_date)
                filtered_data = filtered_data[filtered_data["Date"] >= start_date]
            if end_date:
                end_date = pd.to_datetime(end_date)
                filtered_data = filtered_data[filtered_data["Date"] <= end_date]

            if start_date and end_date and start_date > end_date:
                print("Warning: start_date is after end_date. Result will be empty.")

            if min_duration is not None:
                filtered_data = filtered_data[filtered_data["Borrowing Duration (Days)"] >= min_duration]
            if max_duration is not None:
                filtered_data = filtered_data[filtered_data["Borrowing Duration (Days)"] <= max_duration]

            if min_duration is not None and max_duration is not None and min_duration > max_duration:
                print("Warning: min_duration is greater than max_duration. Result will be empty.")

            if filtered_data.empty:
                print("No transactions matched the given filters.")

            return filtered_data
        except Exception as e:
            print(f"Error filtering transactions: {e}")
            return pd.DataFrame()

    def plot_top_books(self):
        if not self._is_ready():
            return

        try:
            top_books = self.data["Book Title"].value_counts().head(10)
            plt.figure(figsize=(10, 6))
            top_books.plot(kind="bar", color="skyblue")
            plt.title("Top 10 Most Borrowed Books")
            plt.xlabel("Book Title")
            plt.ylabel("Number of Borrows")
            plt.xticks(rotation=45, ha="right")
            plt.tight_layout()
            plt.show()
        except Exception as e:
            print(f"Error generating top books chart: {e}")

    def plot_borrowing_trend(self):
        if not self._is_ready():
            return

        try:
            monthly_borrowing = self.data.groupby("Month").size()
            plt.figure(figsize=(10, 6))
            monthly_borrowing.plot(kind="line", marker="o")
            plt.title("Monthly Borrowing Trend")
            plt.xlabel("Month")
            plt.ylabel("Number of Borrows")
            plt.xticks(rotation=45, ha="right")
            plt.tight_layout()
            plt.show()
        except Exception as e:
            print(f"Error generating monthly trends chart: {e}")

    def plot_genre_distribution(self):
        if not self._is_ready():
            return

        try:
            genre_counts = self.data["Genre"].value_counts()
            plt.figure(figsize=(8, 8))
            plt.pie(genre_counts, labels=genre_counts.index, autopct="%1.1f%%", startangle=140)
            plt.title("Genre Distribution of Borrowed Books")
            plt.show()
        except Exception as e:
            print(f"Error generating genre distribution chart: {e}")

    def plot_heatmap(self):
        if not self._is_ready():
            return

        try:
            heatmap_data = pd.crosstab(self.data["Day"], self.data["Month"])
            plt.figure(figsize=(10, 6))
            sns.heatmap(heatmap_data, annot=True, fmt="d", cmap="YlGnBu")
            plt.title("Heatmap of Borrowing Activity by Day and Month")
            plt.xlabel("Month")
            plt.ylabel("Day of Week (0=Mon .. 6=Sun)")
            plt.tight_layout()
            plt.show()
        except Exception as e:
            print(f"Error generating heatmap: {e}")

    def generate_report(self):
        if not self._is_ready():
            return

        statistics = self.calculate_statistics()
        print("\n" + "=" * 50)
        print("e-library data insights")
        print("=" * 50)

        for key, value in statistics.items():
            print(f"{key}: {value}")
        print("=" * 50)


def show_menu():
    print("\ne-library data insights dashboard")
    print("1. Load data")
    print("2. View statistics")
    print("3. Filter transactions")
    print("4. Generate report")
    print("5. Top 10 books chart")
    print("6. Monthly trends")
    print("7. Genre distribution")
    print("8. Borrowing heatmap")
    print("9. Exit")


def main():
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library_transactions.csv")
    dashboard = LibraryDashboard(csv_path)

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            dashboard.load_data()
        elif choice == "2":
            stats = dashboard.calculate_statistics()
            if stats:
                print(stats)
        elif choice == "3":
            genre = input("Enter genre (leave blank to skip): ").strip() or None
            start_date = input("Enter start date YYYY-MM-DD (leave blank to skip): ").strip() or None
            end_date = input("Enter end date YYYY-MM-DD (leave blank to skip): ").strip() or None
            result = dashboard.filter_transactions(genre=genre, start_date=start_date, end_date=end_date)
            print(result)
        elif choice == "4":
            dashboard.generate_report()
        elif choice == "5":
            dashboard.plot_top_books()
        elif choice == "6":
            dashboard.plot_borrowing_trend()
        elif choice == "7":
            dashboard.plot_genre_distribution()
        elif choice == "8":
            dashboard.plot_heatmap()
        elif choice == "9":
            print("Exiting dashboard...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()