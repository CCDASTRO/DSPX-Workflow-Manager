using System;
using System.Collections;
using System.Globalization;
using System.IO;
using System.Net;
using System.Text.RegularExpressions;
using System.Web.Script.Serialization;
using System.Windows.Forms;

internal static class UpdateCheck
{
    private const string Repository = "CCDASTRO/DSPX-Workflow-Manager";
    private const string TagPrefix = "blueprints-installer-v";
    private const string Caption = "CCDASTRO DSPX Blueprint Updates";
    private const string ApiBase = "https://api.github.com/repos/" + Repository + "/releases";
    private const string ReleaseBase = "https://github.com/" + Repository + "/releases/tag/";

    [STAThread]
    private static int Main(string[] args)
    {
        Version installed;
        if (args.Length != 2 || !TryVersion(args[0], out installed) ||
            (args[1] != "manual" && args[1] != "automatic"))
            return 2;

        bool manual = args[1] == "manual";
        try
        {
            if (!manual && !RecordDailyAttempt(DateTime.UtcNow))
                return 0;

            ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12;
            Version newest = FindNewest(installed);
            if (newest != null)
            {
                var answer = MessageBox.Show(
                    "DSPX blueprint installer v" + newest + " is available.\n\n" +
                    "Installed version: " + installed + "\n\nOpen the GitHub release page?",
                    Caption, MessageBoxButtons.YesNo, MessageBoxIcon.Information);
                if (answer == DialogResult.Yes)
                    System.Diagnostics.Process.Start(ReleaseBase + TagPrefix + newest);
            }
            else if (manual)
            {
                MessageBox.Show("You have the latest DSPX blueprint installer (v" + installed + ").",
                    Caption, MessageBoxButtons.OK, MessageBoxIcon.Information);
            }
            return 0;
        }
        catch (Exception e)
        {
            if (manual)
                MessageBox.Show("Could not check for updates. Try again later.\n\n" + e.Message,
                    Caption, MessageBoxButtons.OK, MessageBoxIcon.Warning);
            return 1;
        }
    }

    internal static bool RecordDailyAttempt(DateTime now)
    {
        string directory = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),
            "CCDASTRO", "DSPX Blueprints");
        Directory.CreateDirectory(directory);
        using (var file = new FileStream(Path.Combine(directory, "last-update-check.txt"),
            FileMode.OpenOrCreate, FileAccess.ReadWrite, FileShare.None))
        {
            DateTime previous;
            var reader = new StreamReader(file);
            if (DateTime.TryParseExact(reader.ReadToEnd(), "O", CultureInfo.InvariantCulture,
                DateTimeStyles.RoundtripKind, out previous) && previous <= now &&
                now - previous < TimeSpan.FromHours(24))
                return false;

            file.SetLength(0);
            file.Position = 0;
            using (var writer = new StreamWriter(file))
                writer.Write(now.ToString("O", CultureInfo.InvariantCulture));
            return true;
        }
    }

    private static Version FindNewest(Version installed)
    {
        Version newest = installed;
        for (int page = 1; ; ++page)
        {
            var request = (HttpWebRequest)WebRequest.Create(ApiBase + "?per_page=100&page=" + page);
            request.UserAgent = "CCDASTRO-DSPX-Blueprints/" + installed;
            request.Accept = "application/vnd.github+json";
            request.Timeout = 8000;
            request.ReadWriteTimeout = 8000;
            using (var response = (HttpWebResponse)request.GetResponse())
            using (var reader = new StreamReader(response.GetResponseStream()))
            {
                var buffer = new char[2 * 1024 * 1024 + 1];
                int length = reader.ReadBlock(buffer, 0, buffer.Length);
                if (length == buffer.Length)
                    throw new InvalidDataException("GitHub release response exceeds the size limit.");
                newest = SelectNewest(new string(buffer, 0, length), newest);
                string link = response.Headers["Link"] ?? "";
                if (!link.Contains("rel=\"next\""))
                    return newest > installed ? newest : null;
            }
        }
    }

    internal static Version SelectNewest(string json, Version minimum)
    {
        var releases = new JavaScriptSerializer().DeserializeObject(json) as IList;
        if (releases == null)
            throw new InvalidDataException("Unexpected GitHub release response.");
        Version newest = minimum;
        foreach (object item in releases)
        {
            var release = item as IDictionary;
            if (release == null || !Equals(release["draft"], false) || !Equals(release["prerelease"], false))
                continue;
            string tag = release["tag_name"] as string;
            Version candidate;
            if (tag == null || !tag.StartsWith(TagPrefix, StringComparison.Ordinal) ||
                !TryVersion(tag.Substring(TagPrefix.Length), out candidate) || candidate <= newest)
                continue;
            var assets = release["assets"] as IList;
            if (assets == null)
                continue;
            foreach (object entry in assets)
            {
                var asset = entry as IDictionary;
                if (asset != null && Equals(asset["state"], "uploaded") && Equals(asset["name"],
                    "CCDASTRO-DSPX-Blueprints-Setup-" + candidate + ".exe"))
                {
                    newest = candidate;
                    break;
                }
            }
        }
        return newest;
    }

    private static bool TryVersion(string value, out Version version)
    {
        version = null;
        return Regex.IsMatch(value, @"\A(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\z") &&
            Version.TryParse(value, out version);
    }
}
