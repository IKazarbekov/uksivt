using System.Text.Json;
using MyWebApi.Models;
using Microsoft.AspNetCore.Mvc;

namespace MyWebApi.Controllers 
{
    [ApiController]
    [Route("api/[controller]")] 
    public class BooksController : ControllerBase
    {
        private static readonly string FilePath = Path.Combine(Directory.GetCurrentDirectory(), "Data", "books.json");

        private static List<Book> LoadBooks()
        {
            var json = System.IO.File.ReadAllText(FilePath);
            return JsonSerializer.Deserialize<List<Book>>(json, new JsonSerializerOptions
            {
                PropertyNameCaseInsensitive = true
            }) ?? new List<Book>();
        }

        private static void SaveBooks(List<Book> books)
        {
            var json = JsonSerializer.Serialize(books, new JsonSerializerOptions
            {
                WriteIndented = true
            });
            System.IO.File.WriteAllText(FilePath, json);
        }

        [HttpGet("GetAll")]
        public ActionResult<List<Book>> GetAll()
        {
            return LoadBooks();
        }

        // GET: api/books
        [HttpGet("GetById/{id}")]
        public ActionResult<Book> GetById(int id)
        {
            var book = LoadBooks().FirstOrDefault(b => b.Id == id);
            if (book is null) return NotFound();
            return book;
        }

        // POST: api/books
        [HttpPost("AddBook")]
        public ActionResult<Book> Add([FromBody] Book newBook)
        {
            var books = LoadBooks();
            // Использована безопасная проверка на пустую коллекцию
            newBook.Id = books.Any() ? books.Max(b => b.Id) + 1 : 1;
            books.Add(newBook);
            SaveBooks(books);
            return CreatedAtAction(nameof(GetById), new { id = newBook.Id }, newBook);
        }

        // PUT: api/books/5
        [HttpPut("UpdateBook/{id}")]
        public IActionResult Update(int id, [FromBody] Book updated)
        {
            var books = LoadBooks();
            var book = books.FirstOrDefault(b => b.Id == id);
            if (book is null) return NotFound();

            book.Title = updated.Title;
            book.Author = updated.Author;
            book.Year = updated.Year;

            SaveBooks(books);
            return NoContent();
        }

        // DELETE: api/books/5
        [HttpDelete("DeleteBook/{id}")]
        public IActionResult Delete(int id)
        {
            var books = LoadBooks();
            var book = books.FirstOrDefault(b => b.Id == id);
            if (book is null) return NotFound();

            books.Remove(book);
            SaveBooks(books);
            return NoContent();
        }
    }
}