# Tableau Dashboard Guide -- Detailed Step-by-Step

This guide walks you through building the Spotify dashboard using **Tableau Public in the browser** (free, no installation needed). Every click is described.

---

## Step 0: Create a Tableau Public Account

1. Go to [https://public.tableau.com](https://public.tableau.com)
2. Click **Sign Up** (top right) and create a free account
3. Verify your email if required

---

## Step 1: Create a New Viz and Upload Data

1. Once logged in, click your **profile icon** (top right) → **Create a Viz**
2. A new editor opens. You'll see a **Connect to Data** screen
3. Click **Upload from computer** or drag and drop `output/master_data.csv`
4. Wait for the upload to finish. You'll see a data preview table
5. **Check the column types** (Tableau auto-detects, but verify):
   - `played_at` → Date & Time (calendar icon)
   - `track_name`, `artist_name`, `album_name`, `day_of_week` → String (Abc icon)
   - `played_hour`, `duration_ms`, `listen_count` → Number (# icon)
   - `minutes_played` → Number (decimal)
   - `played_date` → Date
6. Click **Sheet 1** tab at the bottom to start building

---

## Step 1.5: Create a "Plays" Calculated Field

Tableau Public in the browser does not have a built-in "Number of Records" field. We need to create one manually. This field equals 1 for every row, so when you sum it, you get a count of plays.

1. In the Data panel (left side), click the **dropdown arrow** next to the search bar → **Create Calculated Field**
2. Name it: `Plays`
3. In the formula box, type: `1`
4. Click **OK**
5. You'll now see `Plays` in your Measures list. When dragged onto a shelf, `SUM(Plays)` = number of listening events

**Use `Plays` everywhere this guide says "count" or "number of records".**

---

## Step 2: Understand the Tableau Interface

The editor has these key areas:

```
┌─────────────────────────────────────────────────────┐
│  Toolbar (undo, redo, save, etc.)                   │
├──────────┬──────────────────────────────────────────┤
│          │  Columns shelf  [drag fields here]       │
│  Data    │  Rows shelf     [drag fields here]       │
│  Panel   │──────────────────────────────────────────│
│          │                                          │
│ (left    │     Canvas                               │
│  side,   │     (your chart appears here)            │
│  lists   │                                          │
│  all     │──────────────────────────────────────────│
│  fields) │  Marks card (Color, Size, Label, Detail) │
│          │                                          │
├──────────┴──────────────────────────────────────────┤
│  Sheet tabs (bottom): Sheet 1, Sheet 2, ...         │
└─────────────────────────────────────────────────────┘
```

**Key concepts:**
- **Dimensions** (blue pills): categorical fields (artist, track, day)
- **Measures** (green pills): numeric fields (minutes played, listen count, Plays)
- **Columns shelf**: controls the X-axis
- **Rows shelf**: controls the Y-axis
- **Marks card**: controls color, size, labels, tooltips

---

## Step 3: Build the Worksheets

### Sheet 1: Top 10 Artists

**Goal:** A horizontal bar chart showing which artists you listened to most.

1. You should be on **Sheet 1**. Double-click the tab name at the bottom and rename it to `Top Artists`
2. From the Data panel (left side), find `artist_name` and **drag it to the Rows shelf**
3. Find `Plays` (the calculated field you created) and **drag it to the Columns shelf**
   - It should automatically show `SUM(Plays)` — this counts how many times each artist appears
4. You now see a horizontal bar chart. But it shows ALL artists. Let's filter to top 10:
   - Click on the `artist_name` pill on the Rows shelf
   - Click the dropdown arrow → **Filter**
   - In the filter dialog, go to the **Top** tab
   - Select **By field** → Top **10** by **Sum** of **Plays**
   - Click **OK**
5. **Sort descending**: Click the sort descending button in the toolbar (looks like a bar chart going down), or right-click the axis → Sort → Descending
6. **Add color**: On the Marks card, click **Color** → pick a blue shade
7. **Add labels**: Drag `Plays` to **Label** on the Marks card. Now each bar shows its count

### Sheet 2: Top 10 Tracks

1. Click the **New Worksheet** icon (small tab with a + at the bottom)
2. Rename the tab to `Top Tracks`
3. Drag `track_name` to **Rows**
4. Drag `Plays` to **Columns**
5. Filter to Top 10: click `track_name` pill → dropdown → Filter → Top tab → Top 10 by Sum of Plays
6. Sort descending
7. **Add artist name as a tooltip**: Drag `artist_name` to **Tooltip** on the Marks card. Now when you hover over a bar, it shows the artist
8. Add color and labels like before

### Sheet 3: Listening by Hour of Day

**Goal:** A bar chart showing what hours you listen most (0-23).

1. New worksheet → rename to `Listening by Hour`
2. Drag `played_hour` to **Columns**
   - **Important**: Tableau might treat this as a measure (green). Right-click the pill → **Dimension** to make it blue. This treats each hour as a category, not a sum
3. Drag `Plays` to **Rows**
4. You should see a bar for each hour (0 through 23)
5. **Add color gradient**: Drag `Plays` to **Color** on the Marks card. This makes busier hours darker
6. **Format the axis**: Right-click the X-axis → Edit Axis → set title to "Hour of Day"

### Sheet 4: Listening by Day of Week

1. New worksheet → rename to `Listening by Day`
2. Drag `day_of_week` to **Columns**
3. Drag `Plays` to **Rows**
4. The days might be in alphabetical order (Friday, Monday...). To fix:
   - Right-click `day_of_week` on the Columns shelf → **Sort**
   - Choose **Manual** sort
   - Drag the days into the correct order: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday
5. Add color and labels

### Sheet 5: Listening Timeline

**Goal:** A line or area chart showing when you listened over the date range.

1. New worksheet → rename to `Timeline`
2. Drag `played_date` to **Columns**
   - Tableau may group it by year. Click the `played_date` pill → change to **Exact Date** (or DAY(played_date))
3. Drag `Plays` to **Rows**
4. Change the chart type: In the **Marks card**, change the dropdown from "Automatic" to **Area** or **Line**
5. Add color

### Sheet 6: Top 10 Albums

1. New worksheet → rename to `Top Albums`
2. Drag `album_name` to **Rows**
3. Drag `Plays` to **Columns**
4. Filter to Top 10, sort descending, add color and labels (same steps as Top Artists)

---

## Step 4: Create KPI Cards

KPI cards are single-number worksheets that show summary stats.

### KPI: Total Tracks Played

1. New worksheet → rename to `KPI Tracks`
2. Drag `Plays` to **Text** on the Marks card (NOT to Rows or Columns)
3. You should see a single large number in the center of the canvas (the total count of plays)
4. Click on the number → **Format** → increase font size to 36pt or larger, bold
5. Add a title: Right-click the title area → **Edit Title** → type "Tracks Played"

### KPI: Unique Artists

1. New worksheet → rename to `KPI Artists`
2. Drag `artist_name` to **Text** on the Marks card
3. Click the pill on the Marks card → change aggregation to **Count (Distinct)** (or COUNTD)
4. Format: large font, title "Unique Artists"

### KPI: Unique Tracks

1. New worksheet → rename to `KPI Unique Tracks`
2. Drag `track_name` to **Text** on the Marks card
3. Click the pill → change aggregation to **Count (Distinct)**
4. Format: large font, title "Unique Tracks"

### KPI: Total Minutes

1. New worksheet → rename to `KPI Minutes`
2. Drag `minutes_played` to **Text** on the Marks card
3. It will auto-sum. Format the number to show 0 or 1 decimal place
4. Title: "Minutes Listened"

---

## Step 5: Build the Dashboard

1. Click the **New Dashboard** icon at the bottom (looks like a grid with a +)
2. Set the size: **Dashboard** menu → **Size** → Fixed size → 1400 x 900 (or choose Automatic)
3. You'll see all your worksheets listed on the left panel under **Sheets**

### Arrange the layout:

Drag sheets from the left panel onto the canvas in this order:

```
┌──────────┬──────────┬──────────┬──────────┐
│ KPI:     │ KPI:     │ KPI:     │ KPI:     │
│ Tracks   │ Unique   │ Unique   │ Minutes  │
│ Played   │ Artists  │ Tracks   │ Listened │
├──────────┴──────────┼──────────┴──────────┤
│                     │                     │
│   Top Artists       │   Top Tracks        │
│                     │                     │
│                     │                     │
├─────────────────────┼─────────────────────┤
│                     │                     │
│  Listening by Hour  │  Listening by Day   │
│                     │                     │
│                     │                     │
├─────────────────────┴─────────────────────┤
│                                           │
│              Timeline                     │
│                                           │
└───────────────────────────────────────────┘
```

**Tips for arranging:**
- Drag a sheet onto the canvas. A grey highlight shows where it will land
- Use **horizontal** and **vertical** containers from the Objects panel (bottom left) to organize the layout
- Resize by dragging the borders between sheets

### Add a title:

1. From the **Objects** panel (bottom left), drag **Text** to the top of the dashboard
2. Type: "My Spotify Recently Played" (or whatever you like)
3. Format: large, bold, centered

---

## Step 6: Add Interactivity (Filter Actions)

This is what makes the dashboard powerful: clicking on an artist filters everything else.

1. Go to **Dashboard** menu → **Actions**
2. Click **Add Action** → **Filter**
3. Configure:
   - **Name**: "Filter by Artist"
   - **Source Sheets**: check `Top Artists`
   - **Target Sheets**: check ALL other sheets (Top Tracks, Listening by Hour, Listening by Day, Timeline, Top Albums, all KPIs)
   - **Run action on**: **Select** (click)
   - **Clearing the selection will**: **Show all values**
4. Click **OK** twice

Now when you click an artist bar in the Top Artists chart, all other charts filter to show only that artist's data. Click the empty area to reset.

**Optional: Add more filter actions:**
- Filter by track (click a track → filter everything)
- Filter by day of week (click a day → see what you listened to that day)

---

## Step 7: Formatting and Polish

### Remove clutter:
- Right-click any chart title you don't want → **Hide Title**
- Right-click gridlines → **Format** → set gridlines to None
- Right-click borders → reduce or remove

### Color palette:
- Use a consistent color. Spotify green is `#1DB954`, but your portfolio uses blue `#0076df`
- On each chart's Marks card → Color → Edit Colors → pick your color

### Tooltips:
- Click **Tooltip** on the Marks card for any sheet
- Customize what shows on hover. Example for Top Artists:
  ```
  Artist: <artist_name>
  Plays: <SUM(Plays)>
  ```

---

## Step 8: Save and Publish

1. Click **File** → **Save to Tableau Public**
2. Give it a name: "Spotify Recently Played Dashboard"
3. Click **Save**
4. It will open in your browser with a shareable URL
5. Copy the URL -- you can add this to your portfolio!

---

## Troubleshooting

| Problem | Solution |
|---|---|
| Can't find "Number of Records" | Create a calculated field called `Plays` with formula `1` (see Step 1.5) |
| Days of week in wrong order | Right-click the pill → Sort → Manual → drag into correct order |
| Dates grouped by year | Click the date pill → change to Exact Date or DAY |
| `played_hour` summed instead of categorical | Right-click the pill → Dimension |
| Filter action not working | Check Dashboard → Actions → make sure source and target sheets are correct |
| Data looks wrong after filtering | Click empty area on the source chart to clear the filter |
| Bars not sorted | Click the sort descending button in the toolbar, or right-click axis → Sort |
