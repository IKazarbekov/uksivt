using System.Text.Json;
using MyWebApi.Models;
using Microsoft.AspNetCore.Mvc;
using System.Runtime.ExceptionServices;

namespace MyWebApi.Controllers // Рекомендую добавить папку Controllers в namespace
{
    [ApiController]
    [Route("api/[controller]")]
    public class MovieController : ControllerBase
    {
        private static readonly string FilePath = Path.Combine(Directory.GetCurrentDirectory(), "Data", "movies.json");
        private static List<Movie> LoadMovie()
        {
            var json = System.IO.File.ReadAllText(FilePath);
            return JsonSerializer.Deserialize<List<Movie>>(json, new JsonSerializerOptions
            {
                PropertyNameCaseInsensitive = true
            }) ?? new List<Movie>();
        }

        private static void SaveMovie(List<Movie> movie)
        {
            var json = JsonSerializer.Serialize(movie, new JsonSerializerOptions
            {
                WriteIndented = true
            });
            System.IO.File.WriteAllText(FilePath, json);
        }

        [HttpGet("GetAll")]
        public ActionResult<List<Movie>>GetAll(){
            return LoadMovie();
        }

        [HttpGet("GetById/{id}")]
        public ActionResult<Movie> GetById(int id)
        {
            var movie = LoadMovie().FirstOrDefault(m => m.Id == id);
            if (movie is null) return NotFound();
            return movie;
        }

        [HttpGet("GetByGenre/{genreName}")]
        public ActionResult<List<Movie>> GetByGenre(string genreName)
        {
            return LoadMovie().Where(m => m.Genre == genreName).ToList();
        }

        [HttpGet("GetByYear/{year}")]
        public ActionResult<List<Movie>> GetByYear(string year)
        {
            return LoadMovie().Where(m => m.Year == int.Parse(year)).ToList();
        }

        [HttpGet("GetTopRated/{rate}")]
        public ActionResult<List<Movie>> GetTopRated(int rate)
        {
            return LoadMovie().Where(m => m.Rating >= rate).ToList();
        }
        
        [HttpGet("GetStats")]
        public ActionResult<Dictionary<string, string>> GetStats()
        {
            var movies = LoadMovie();
            return new Dictionary<string, string>()
            {
                {"Кол-во", "" + movies.Count},
                {"Средний рейтинг", "" + movies.Average(m => m.Rating)},
                {"Самый новый", movies.OrderByDescending(m => m.Year).First().Title},
                {"Самый старый", movies.OrderBy(m => m.Year).First().Title},
            };
        }

        [HttpPost("Add")]
        public IActionResult Add([FromBody] Movie movie)
        {
            var movies = LoadMovie();
            var id = movies.OrderByDescending(m => m.Id).FirstOrDefault().Id;
            movie.Id = id + 1;
            movies.Add(movie);
            SaveMovie(movies);
            return NoContent();
        }

        [HttpPut("Update/{Id}")]
        public IActionResult Update(int Id, [FromBody] Movie movie1)
        {
            var movies = LoadMovie();
            Movie movie = movies.FirstOrDefault(m => m.Id == Id);
            movie.Title = movie1.Title;
            movie.Director = movie1.Director;
            movie.Year = movie1.Year;
            movie.Genre = movie1.Genre;
            movie.Rating = movie1.Rating;
            movie.DurationMinutes = movie1.DurationMinutes;
            movie.IsWatched = movie1.IsWatched;
            SaveMovie(movies);
            return NoContent();
        }

        [HttpDelete("Delete/{Id}")]
        public IActionResult Delete(int Id)
        {
            var movies = LoadMovie();
            Movie movie = movies.FirstOrDefault(m => m.Id == Id);
            movies.Remove(movie);
            SaveMovie(movies);
            return NoContent();
        }
    }
}